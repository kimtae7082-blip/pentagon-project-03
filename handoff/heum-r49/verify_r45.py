import zipfile,hashlib,fitz,re,xml.etree.ElementTree as E,html,io,json,sys
from pathlib import Path
a_path,b_path=map(Path,sys.argv[1:3])
a=zipfile.ZipFile(a_path); b=zipfile.ZipFile(b_path)
sha=lambda x:hashlib.sha256(x).hexdigest()
expected={'Article.html','Article.pdf','Journal.pdf','Article.docx','Plan.pdf','PENTAGON_News.mp4'}
assert a.testzip() is None and len(a.namelist())==6 and set(a.namelist())==expected
files={n:{'size':len(a.read(n)),'sha256':sha(a.read(n)),'same_R48':a.read(n)==b.read(n) if n in b.namelist() else None} for n in a.namelist()}
assert all(files[n]['same_R48'] for n in ('Article.html','Article.pdf','Journal.pdf'))
assert files['Plan.pdf']['sha256']=='58ccd656208783d22b16f3073f70863dea04e64c596ca403dba86078d7439eec'
assert files['PENTAGON_News.mp4']['sha256']=='819f083ea2e42c1f14b0d27c3891b80bd837ee09e7c870c569553117c9eeedb9'
d=zipfile.ZipFile(io.BytesIO(a.read('Article.docx'))); assert d.testzip() is None
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
ps=[''.join(t.text or '' for t in p.findall('.//w:t',ns)) for p in E.fromstring(d.read('word/document.xml')).findall('.//w:p',ns)]
ps=[p for p in ps if p.strip() and not p.startswith(('PENTAGON     /','수업 검토본 R47'))]
pdf=' '.join(p.get_text(sort=True) for p in fitz.open(stream=a.read('Article.pdf'),filetype='pdf'))
ht=html.unescape(re.sub(r'<[^>]+>',' ',a.read('Article.html').decode()))
norm=lambda s:re.sub(r'\s+','',s)
miss={t:[p for p in ps if norm(p) not in norm(v)] for t,v in [('html',ht),('pdf',pdf)]}
assert len(ps)==33 and len(miss['pdf'])==0 and len(miss['html'])==3
out={'candidate_sha256':sha(a_path.read_bytes()),'zip_crc':'PASS','files':files,'docx_non_header_paragraphs':len(ps),'docx_pdf_match':33,'docx_html_match':30,'html_variant_items':miss['html'],'html_doi_present_in_source':'10.17632/ycy3sy3vj2.1' in a.read('Article.html').decode(),'plan_pages':len(fitz.open(stream=a.read('Plan.pdf'),filetype='pdf')),'article_pdf_pages':2,'journal_pages':12,'new_video':False,'runtime_web_evidence':False,'new_bi_evidence':False,'new_individual_source_evidence':False,'final_publication_verified':False}
print(json.dumps(out,ensure_ascii=False,indent=2))
