"""Render build: retain the original V4 pages and adapt contact and SEO URLs."""
import os, shutil, re, html, json
from pathlib import Path
from urllib.parse import urljoin
from xml.sax.saxutils import escape
source=Path("site")
out=Path("dist")
if out.exists(): shutil.rmtree(out)
shutil.copytree(source,out)
base=os.environ.get("RENDER_EXTERNAL_URL","").rstrip("/")
if not base.startswith("https://"): raise SystemExit("RENDER_EXTERNAL_URL is required")
email="at.a.glance.marketing@outlook.com"
urls=[]
forms=0
for p in sorted(out.rglob("*.html")):
    s=p.read_text(encoding="utf-8")
    rel=p.relative_to(out).as_posix()
    # Keep existing explicit index.html URLs consistent with internal links.
    url=base+"/"+rel if rel!="index.html" else base+"/"
    if rel=="privacy/index.html":
        s=s.replace("The site is designed to use Netlify for hosting and form processing.", "This website uses Render for static hosting and FormSubmit for processing inquiry forms and sending their contents to our business email. FormSubmit and its spam-prevention providers may process information supplied in the form. Please do not include sensitive personal information.")
        s=s.replace("This notice describes the planned handling","This notice describes the handling")
    old='<form class="contact-form" name="consultation" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="consultation"><p class="hidden"><label>Leave this blank <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
    if old in s:
        replacement=f'<form class="contact-form" name="consultation" method="POST" action="https://formsubmit.co/{email}"><input type="hidden" name="_next" value="{html.escape(base+"/thanks.html",quote=True)}"><input type="hidden" name="_subject" value="New website inquiry | At a Glance Marketing"><input type="hidden" name="_template" value="table"><input type="hidden" name="source_page" value="{html.escape(url,quote=True)}"><p class="hidden"><label>Leave this blank <input name="_honey" tabindex="-1" autocomplete="off"></label></p>'
        s=s.replace(old,replacement)
        s=s.replace("By submitting, you agree that we may contact you about your inquiry.", "By submitting, you agree that we may contact you about your inquiry. FormSubmit processes this form to deliver your message.")
        forms+=1
    if rel not in ("404.html","thanks.html"):
        s=s.replace("</head>",f'<link rel="canonical" href="{html.escape(url,quote=True)}"><meta property="og:url" content="{html.escape(url,quote=True)}"></head>',1)
        urls.append(url)
    s=re.sub(r'(<meta property="og:image" content=")([^"]+)(")',lambda m:m[1]+html.escape(urljoin(url,m[2]),quote=True)+m[3],s)
    def enrich_schema(match):
        data=json.loads(match.group(1))
        for node in data.get("@graph", [data]):
            kind=node.get("@type")
            if kind=="Organization":
                node.update({"@id":base+"/#organization","url":base+"/","logo":base+"/assets/brand/logo-horizontal-red.svg"})
            elif kind=="WebSite":
                node.update({"@id":base+"/#website","url":base+"/","publisher":{"@id":base+"/#organization"}})
            elif kind=="WebPage":
                node.update({"@id":url+"#webpage","url":url,"isPartOf":{"@id":base+"/#website"}})
            elif kind=="Service":
                node.update({"url":url,"provider":{"@id":base+"/#organization"}})
        return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace("</","<\\/")+'</script>'
    s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',enrich_schema,s,flags=re.S)
    p.write_text(s,encoding="utf-8")
assert forms==5, f"Expected five inquiry forms; found {forms}"
assert len(urls)==26, f"Expected 26 indexable pages; found {len(urls)}"
(out/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+base+"/sitemap.xml\n")
(out/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+escape(u)+'</loc></url>\n' for u in urls)+'</urlset>\n')
print(f"Published {len(urls)} indexable pages and {forms} configured inquiry forms.")
