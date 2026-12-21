// Echoes Pro: Stripe webhook -> public.pro
// Deploy: supabase functions deploy stripe-webhook --no-verify-jwt
// Secrets: STRIPE_WEBHOOK_SECRET=whsec_... (required), STRIPE_PAYMENT_LINK=plink_... (optional)
// No Stripe API key is needed: the function only verifies webhook signatures.
// Stripe events to send: checkout.session.completed, checkout.session.async_payment_succeeded, charge.refunded
import Stripe from "npm:stripe@17";

const stripe = new Stripe("sk_unused"); // only stripe.webhooks is used, which makes no API calls
const WHSEC = Deno.env.get("STRIPE_WEBHOOK_SECRET") ?? "";
const LINK = Deno.env.get("STRIPE_PAYMENT_LINK") ?? ""; // optional: only this Payment Link grants Pro
const DB = Deno.env.get("SUPABASE_URL") + "/rest/v1/pro";
// Legacy service_role JWT if the project still has it, else the new secret key (sb_secret_...)
function secretKey(): string {
  const legacy = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  if (legacy) return legacy;
  try {
    const keys = JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") ?? "{}");
    return keys.default ?? Object.values(keys)[0] ?? "";
  } catch { return ""; }
}
const KEY = secretKey();
const H: Record<string, string> = { apikey: KEY, "Content-Type": "application/json" };
if (KEY.startsWith("eyJ")) H.Authorization = "Bearer " + KEY; // sb_secret_ keys go in apikey only
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

async function grant(s: Stripe.Checkout.Session) {
  if (s.payment_status !== "paid") return "not paid yet";
  if (LINK && s.payment_link !== LINK) return "other payment link";
  const uid = s.client_reference_id ?? "";
  if (!UUID.test(uid)) return "no account id";
  const pi = typeof s.payment_intent === "string" ? s.payment_intent : s.payment_intent?.id ?? null;
  const r = await fetch(DB + "?on_conflict=user_id", {
    method: "POST",
    headers: { ...H, Prefer: "resolution=merge-duplicates,return=minimal" },
    body: JSON.stringify({ user_id: uid, session_id: s.id, payment_intent: pi }),
  });
  // 409 = the account was deleted (foreign key): nothing to grant
  if (!r.ok && r.status !== 409) throw new Error("db " + r.status + " " + (await r.text()));
  return "granted";
}

async function revoke(c: Stripe.Charge) {
  if (!c.refunded || !c.payment_intent) return "partial refund, kept";
  const pi = typeof c.payment_intent === "string" ? c.payment_intent : c.payment_intent.id;
  const r = await fetch(DB + "?payment_intent=eq." + encodeURIComponent(pi), { method: "DELETE", headers: H });
  if (!r.ok) throw new Error("db " + r.status);
  return "revoked";
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("POST only", { status: 405 });
  let ev: Stripe.Event;
  try {
    ev = await stripe.webhooks.constructEventAsync(await req.text(), req.headers.get("stripe-signature") ?? "", WHSEC);
  } catch (e) {
    return new Response("bad signature: " + (e as Error).message, { status: 400 });
  }
  try {
    let out = "ignored";
    if (ev.type === "checkout.session.completed" || ev.type === "checkout.session.async_payment_succeeded") out = await grant(ev.data.object);
    else if (ev.type === "charge.refunded") out = await revoke(ev.data.object);
    return new Response(out);
  } catch (e) {
    console.error(e);
    return new Response("error", { status: 500 }); // Stripe retries
  }
});
