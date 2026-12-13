import os,time
from docling.document_converter import DocumentConverter
d='/workspace/skill-marketplace/research/scrapy/RAW/pdfs'; o='/workspace/skill-marketplace/research/scrapy/RAW/docling'; os.makedirs(o,exist_ok=True)
c=DocumentConverter()
for f in sorted(os.listdir(d)):
    if not f.endswith('.pdf'): continue
    t=time.time()
    try:
        r=c.convert(os.path.join(d,f)); md=r.document.export_to_markdown()
        open(os.path.join(o,f[:-4]+'.md'),'w').write(md); print('OK',f,len(md),round(time.time()-t,1),flush=True)
    except Exception as e: print('ERR',f,e,flush=True)
print('DLDONE')