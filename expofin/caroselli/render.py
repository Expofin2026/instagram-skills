import json, sys, html, os
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#0b0d10}
.s>*{position:relative;z-index:1}
.s{width:1080px;height:1350px;background:#0b0d10;color:#f4f6f8;font-family:Inter,sans-serif;position:relative;padding:150px 130px;display:flex;flex-direction:column;justify-content:center;overflow:hidden}
.s:before{content:"";position:absolute;right:-220px;top:-220px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,#1ea7e155,transparent 70%)}
.num{position:absolute;top:70px;right:90px;font-size:32px;color:#8a96a3;font-weight:600}
.handle{position:absolute;bottom:70px;left:90px;font-size:30px;color:#8a96a3;font-weight:600}
.logo{position:absolute;bottom:62px;right:90px;font-size:44px;font-weight:900;color:#1ea7e1;font-style:italic}
h1{font-family:'Inter Display',Inter,sans-serif;font-weight:900;line-height:1.02;letter-spacing:-2px}
.cover h1{font-size:118px}
.cover h1 em{color:#1ea7e1;font-style:normal}
.cover p{font-size:44px;margin-top:48px;color:#c9d2db;line-height:1.3}
.stake h1,.step h1,.table h1,.cta h1{font-size:84px}
p{font-size:46px;line-height:1.32;margin-top:40px;color:#dfe5ea}
.badge{width:130px;height:130px;border-radius:50%;background:#1ea7e1;color:#0b0d10;font-size:72px;font-weight:900;display:flex;align-items:center;justify-content:center;margin-bottom:50px}
.big .label{font-size:60px;font-weight:800;color:#1ea7e1;text-transform:uppercase}
.big .v{font-family:'Inter Display';font-size:260px;font-weight:900;letter-spacing:-8px;line-height:1}
table{width:100%;border-collapse:collapse;margin-top:50px;font-size:44px}
td{padding:26px 10px;border-bottom:2px solid #2a3139;color:#f4f6f8}
tr:first-child td{color:#8a96a3;font-size:34px;font-weight:600}
td:last-child{text-align:right;font-weight:800;color:#1ea7e1}
table + p{font-size:32px;color:#8a96a3}
.cta{background:#1ea7e1;color:#0b0d10}.cta p{color:#0b0d10}.cta .num,.cta .handle{color:#0b0d10}.cta .logo{color:#0b0d10}
"""
def slide(s,i,n):
    e=html.escape
    if s['kind']=='cover':
        body=f"<h1><em>{e(s['h'])}</em></h1><p>{e(s['p'])}</p>"
    elif s['kind']=='step':
        body=f"<div class=badge>{e(s['n'])}</div><h1>{e(s['h'])}</h1><p>{e(s['p'])}</p>"
    elif s['kind']=='big':
        body=f"<div class=label>{e(s['h'])}</div><div class=v>{e(s['big'])}</div><p>{e(s['p'])}</p>"
    elif s['kind']=='table':
        rows=''.join('<tr>'+''.join(f'<td>{e(c)}</td>' for c in r)+'</tr>' for r in s['rows'])
        body=f"<h1>{e(s['h'])}</h1><table>{rows}</table><p>{e(s['p'])}</p>"
    else:
        body=f"<h1>{e(s['h'])}</h1><p>{e(s['p'])}</p>"
    return f"<section class='s {s['kind']}'><div class=num>{i}/{n}</div>{body}<div class=handle>@expofin_enjoyfuture</div><div class=logo>ef</div></section>"
data=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
n=len(data['slides'])
doc="<html><head><meta charset=utf-8><style>"+CSS+"</style></head><body>"+''.join(slide(s,i+1,n) for i,s in enumerate(data['slides']))+"</body></html>"
open(os.path.join(out,'slides.html'),'w').write(doc)
print(os.path.join(out,"slides.html"))
