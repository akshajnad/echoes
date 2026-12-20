"""Build platform variants of Echoes from the canonical index.html.

  python3 tools/build.py            -> portals/crazygames/, portals/poki/, and their .zip files in dist/
  python3 tools/build.py artifact   -> also writes the claude.ai artifact copy to the path given by ARTIFACT_OUT

Fonts (Lilita One, Nunito: SIL Open Font License) are embedded for portals, which block or discourage external requests.
"""
import base64, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(ROOT, 'index.html')).read()
FONTS = os.path.join(ROOT, 'tools', 'fonts')

GOOGLE_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
                '<link href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@600;800&display=swap" rel="stylesheet">')

def b64(name):
    return base64.b64encode(open(os.path.join(FONTS, name), 'rb').read()).decode()

def embedded_fonts():
    faces = [('Lilita One', 400, 'lilita-one-latin-400-normal.woff2'),
             ('Nunito', 600, 'nunito-latin-600-normal.woff2'),
             ('Nunito', 800, 'nunito-latin-800-normal.woff2')]
    css = ''.join("@font-face{font-family:'%s';font-weight:%d;font-style:normal;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}" % (f, w, b64(n)) for f, w, n in faces)
    return '<style>' + css + '</style>'

def sub(s, a, b):
    assert s.count(a) == 1, a[:60]
    return s.replace(a, b)

def set_const(s, pattern, value):
    new, n = re.subn(pattern, value, s, count=1)
    assert n == 1, pattern
    return new

SITE_CONTENT = re.compile(r'<!--site-content-->.*?<!--/site-content-->\n?', re.S)

def game_only(s):
    """Drop the own-site article under the game: portals and the artifact show the game alone."""
    s, n = SITE_CONTENT.subn('', s)
    assert n == 1, 'site-content block'
    return sub(s, '</style></head>', 'html,body{overflow:hidden}\n</style></head>')

def portal(platform):
    s = game_only(SRC)
    s = set_const(s, r"const PLATFORM='[a-z]+';", "const PLATFORM='%s';" % platform)
    s = set_const(s, r"const ADS=\{client:'[^']*',", "const ADS={client:'',")
    s = set_const(s, r"const PUBLIC_URL='[^']*';", "const PUBLIC_URL='';")       # no outgoing links on portals
    s = s.replace('<meta name="google-adsense-account" content="ca-pub-7512885816076767">\n', '')
    s = sub(s, GOOGLE_FONTS, embedded_fonts())
    if platform == 'crazygames':
        s = sub(s, '<meta charset="utf-8">', '<meta charset="utf-8">\n<script src="https://sdk.crazygames.com/crazygames-sdk-v3.js"></script>')
    if platform == 'poki':
        s = sub(s, '<meta charset="utf-8">', '<meta charset="utf-8">\n<script src="https://game-cdn.poki.com/scripts/v2/poki-sdk.js"></script>')
        # Poki blocks external requests: no global leaderboard there
        s = set_const(s, r"const LB=\{url:'[^']*',key:'[^']*'\};", "const LB={url:'',key:''};")
        # Poki: the plain continue button is green and at least as large as any reward button
        s = sub(s, '.pri{background:var(--coral);color:#fff;box-shadow:0 5px 0 #b3302a}',
                   '.pri{background:#2fb24f;color:#fff;box-shadow:0 5px 0 #1e7a35}')
    return s

def artifact():
    s = game_only(SRC)
    s = set_const(s, r"const LB=\{url:'[^']*',key:'[^']*'\};", "const LB={url:'',key:''};")   # page CSP blocks outside calls
    s = set_const(s, r"const ADS=\{client:'[^']*',", "const ADS={client:'',")
    s = sub(s, '<button id="mute" aria-label="Toggle sound">Sound on</button>',
               '<button id="mute" aria-label="Toggle sound">Sound on</button><claude-share></claude-share>')
    return s

def main():
    os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
    for p in ('crazygames', 'poki'):
        d = os.path.join(ROOT, 'portals', p)
        os.makedirs(d, exist_ok=True)
        html = portal(p)
        open(os.path.join(d, 'index.html'), 'w').write(html)
        z = os.path.join(ROOT, 'dist', 'echoes-%s.zip' % p)
        with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
            zf.writestr('index.html', html)
        print(p, len(html) // 1024, 'KB ->', z)
    if len(sys.argv) > 1 and sys.argv[1] == 'artifact':
        out = os.environ['ARTIFACT_OUT']
        open(out, 'w').write(artifact())
        print('artifact ->', out)

main()
