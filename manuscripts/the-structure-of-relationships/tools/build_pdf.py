from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from html import escape
from urllib.parse import urlsplit, unquote
import posixpath, sys, re, json, base64, mimetypes
from playwright.sync_api import sync_playwright
import argparse, tempfile, os
editions = {
    'illustrated-introduction': 'Illustrated Introduction',
    'research-edition': 'Research Edition',
}
parser=argparse.ArgumentParser(description='Print a manuscript EPUB to PDF with Chromium.')
parser.add_argument('--edition', choices=editions, default='illustrated-introduction')
parser.add_argument('--source', type=Path)
parser.add_argument('--output', type=Path)
parser.add_argument('--chromium', default=os.environ.get('MANUSCRIPT_CHROMIUM'))
args=parser.parse_args()
art = args.edition == 'illustrated-introduction'
exports = Path(__file__).resolve().parents[1] / args.edition / 'exports'
stem = 'the-structure-of-relationships-' + args.edition
src = (args.source or exports / (stem + '.epub')).resolve()
out = (args.output or exports / (stem + '.pdf')).resolve()
tmp=tempfile.TemporaryDirectory(prefix='art_print_');work=Path(tmp.name);root=work/'art';root.mkdir()
with ZipFile(src) as z: z.extractall(root)
root=root/'EPUB'; opf=E.parse(str(root/'content.opf')); manifest={e.get('id'):e.get('href') for e in opf.xpath('//*[local-name()="manifest"]/*')}; spine=[manifest[e.get('idref')] for e in opf.xpath('//*[local-name()="spine"]/*')]; prefixes={p:'s'+str(i) for i,p in enumerate(spine)}
print('Source',src.name,len(spine),'spine items',flush=True)
parts=[]
for path in spine:
  doc=E.parse(str(root/path)); body=doc.xpath('//*[local-name()="body"]')[0]; pref=prefixes[path]
  for el in list(body.iter()):
    if not isinstance(el.tag,str): continue
    name=E.QName(el).localname
    if name in ('annotation','annotation-xml') and E.QName(el).namespace=='http://www.w3.org/1998/Math/MathML':
      el.getparent().remove(el); continue
    if el.get('id'): el.set('id',pref+'-'+el.get('id'))
    for attr in ['href','src','{http://www.w3.org/1999/xlink}href','poster']:
      v=el.get(attr)
      if not v: continue
      u=urlsplit(v)
      if u.scheme or u.netloc: continue
      target=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(u.path))) if u.path else path
      if target in prefixes: v='#'+prefixes[target]+('-'+unquote(u.fragment) if u.fragment else '')
      else: v=target+('#'+u.fragment if u.fragment else '')
      if attr.startswith('{'): del el.attrib[attr]; el.set('href',v)
      else: el.set(attr,v)
    for attr in ['aria-labelledby','aria-describedby']:
      if el.get(attr): el.set(attr,' '.join(pref+'-'+s for s in el.get(attr).split()))
    el.tag=name
    for a in list(el.attrib):
      if a.startswith('{'):
        q=E.QName(a); val=el.attrib.pop(a)
        el.set(('data-epub-' if q.namespace=='http://www.idpf.org/2007/ops' else '')+q.localname,val)
  E.cleanup_namespaces(body)
  text=''.join(E.tostring(c,encoding='unicode',method='html') for c in body)
  klass='spine-item'
  if path.endswith('cover.xhtml'):
    klass+=' cover-page'; cover=next(e.get('href') for e in opf.xpath('//*[local-name()="manifest"]/*') if e.get('properties')=='cover-image')
    text=f'<img src="{escape(cover)}" alt="Book cover">'
  elif path.endswith('title_page.xhtml'): klass+=' title-page'
  elif path=='nav.xhtml': klass+=' contents-page'
  else: klass+=' content-page'
  parts.append(f'<div class="{klass}" id="{pref}">{text}</div>')
css=(root/'styles/stylesheet1.css').read_text()
w,h,mx,mt,mb=(7,9.5,.78,.72,.72) if art else (8,10.5,.80,.72,.73)
print_css=f'''
@page {{size:{w}in {h}in; margin:{mt}in {mx}in {mb}in; @bottom-center {{content:counter(page);font:9pt "Liberation Serif",serif;color:#666;}}}}
@page cover {{size:{w}in {h}in;margin:0;@bottom-center {{content:none;}}}}
@page title {{@bottom-center {{content:none;}}}}
html,body {{margin:0!important;padding:0!important;max-width:none!important;background:white;color:#171717;}}
body {{font-family:"Liberation Serif","Noto Serif",serif;font-size:{12 if art else 11}pt;line-height:{1.48 if art else 1.49};print-color-adjust:exact;-webkit-print-color-adjust:exact;}}
.spine-item {{break-before:page;width:100%;}}
.cover-page {{page:cover;break-before:auto;break-after:page;display:flex;align-items:center;justify-content:center;width:{w}in;height:{h}in;margin:0!important;padding:0!important;}}
.cover-page > img {{width:100%;height:100%;max-height:none;object-fit:contain;display:block;}}
.title-page {{page:title;padding:0;margin:0!important;}}
.titlepage {{margin:1.4in 0 0!important;max-width:none!important;}}
.titlepage h1.title {{font-size:26pt;line-height:1.15;}}
section.level1,nav {{max-width:none!important;}}
.content-page > section > :first-child,.contents-page > nav > h1:first-child {{margin-top:0.12in;}}
h1,h2,h3,h4,h5,h6 {{break-after:avoid;page-break-after:avoid;}}
p {{orphans:3;widows:3;}}
a {{overflow-wrap:anywhere;}}
nav[hidden],nav[data-epub-type="landmarks"] {{display:none!important;}}
.contents-page nav ol {{padding-left:1.1em;}}
.contents-page nav li {{break-inside:avoid;margin:.24em 0;}}
.contents-page nav li:has(ol) {{break-inside:auto;}}
.contents-page a {{text-decoration:none;border:0;}}
.contents-page nav > ol {{padding-left:0;}}
figure {{display:block!important;width:auto!important;break-inside:avoid;break-before:auto!important;page-break-before:auto!important;}}
figure img {{max-width:100%;max-height:{5.7 if art else 6.35}in!important;object-fit:contain;width:auto;height:auto;}}
figure.art-plate img {{width:100%;max-height:{6.1 if art else 6.35}in!important;object-fit:contain;}}
figcaption {{break-before:avoid;}}
img,svg {{max-width:100%;}}
.equation img {{max-width:100%;max-height:1.4in;object-fit:contain;}}
table {{max-width:100%;width:100%;table-layout:auto;break-inside:auto;overflow-wrap:anywhere;}}
.table-group {{break-inside:auto!important;page-break-inside:auto!important;}}
tr {{break-inside:avoid;}} thead {{display:table-header-group;}} th,td {{overflow-wrap:anywhere;}}
aside.table-box {{break-before:auto!important;}}
.inset,.explainer,.notebook {{box-decoration-break:clone;-webkit-box-decoration-break:clone;}}
math {{font-family:"STIX Math","Asana Math","DejaVu Math TeX Gyre",serif;}}
math[display="block"] {{display:block;overflow:visible!important;max-width:none!important;}}
.display-equation {{break-inside:avoid;}}
.display-equation p {{display:block!important;position:relative;padding-right:2.0em;}}
.display-equation math {{display:block!important;max-width:none!important;overflow:visible!important;}}
.eqno {{position:absolute;right:0;top:50%;transform:translateY(-50%);margin-left:0;white-space:nowrap;}}
annotation,annotation-xml {{display:none!important;}}
'''
title = escape('The Structure of Relationships — ' + editions[args.edition])
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>'+title+'</title><style>'+css+print_css+'</style></head><body>'+''.join(parts)+'</body></html>'
# Embed local assets, so no browser network or file navigation is required.
def embed(m):
    path=root/unquote(m.group(2))
    if not path.is_file(): return m.group(0)
    mime=mimetypes.guess_type(str(path))[0] or 'application/octet-stream'
    return m.group(1)+'"data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode()+'"'
html=re.sub(r'(src=|href=)"(media/[^"]+)"',embed,html)
(root/'print.html').write_text(html)
with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=args.chromium,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
  page=browser.new_page(viewport={'width':round((w-2*mx)*96),'height':1000})
  page.on('console',lambda msg: print('console',msg.text[:180],flush=True) if msg.type=='error' else None)
  page.set_content(html,wait_until='load',timeout=120000)
  page.emulate_media(media='print'); page.evaluate('document.fonts.ready')
  stats=page.evaluate('''() => {let resized=0,missing=[],widest=[];for(const m of document.querySelectorAll('math')){const isBlock=m.getAttribute('display')==='block'||m.closest('.display-equation');const parent=m.parentElement;const limit=(isBlock?parent.clientWidth-(m.closest('.display-equation')?32:0):Math.min(parent.clientWidth,document.body.clientWidth))-4;if(limit<30)continue;let inner=m.firstElementChild;if(inner?.localName==='semantics')inner=inner.firstElementChild||inner;let w=inner?.getBoundingClientRect().width||m.getBoundingClientRect().width;if(w>limit+2){let f=parseFloat(getComputedStyle(m).fontSize);m.style.fontSize=(f*limit/w*.98)+'px';resized++;widest.push([Math.round(w),Math.round(limit),m.textContent.slice(0,75)]);}}for(const img of document.images){if(!img.complete||img.naturalWidth===0)missing.push(img.src);}return {resized,missing,widest:widest.sort((a,b)=>b[0]-a[0]).slice(0,10),math:document.querySelectorAll('math').length,images:document.images.length,brokenLinks:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.getAttribute('href')).slice(0,20),over:[...document.querySelectorAll('table')].filter(t=>t.scrollWidth>t.parentElement.clientWidth+3).map(t=>[t.scrollWidth,t.parentElement.clientWidth,t.innerText.slice(0,90)])};}''')
  print('layout diagnostics',json.dumps(stats,ensure_ascii=False),flush=True)
  out.parent.mkdir(parents=True, exist_ok=True)
  page.pdf(path=str(out),prefer_css_page_size=True,print_background=True,outline=True,tagged=True)
  browser.close()
print('Output',out,out.stat().st_size,flush=True)
if stats['missing'] or stats['brokenLinks'] or stats['over']:
    raise ValueError('Print diagnostics failed; inspect the output.')
tmp.cleanup()
