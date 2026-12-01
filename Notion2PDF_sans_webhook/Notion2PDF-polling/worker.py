import logging, os, re, uuid
from notion_extractor import page_title, properties, extract_blocks
from pdf_generator import generate_pdf

log=logging.getLogger('notion2pdf.worker')
STATUS_PROP=os.getenv('NOTION_STATUS_PROPERTY','Export PDF')
PDF_PROP=os.getenv('NOTION_PDF_PROPERTY','PDF')
REQUESTED=os.getenv('NOTION_REQUESTED_STATUS','Demandé')
DONE=os.getenv('NOTION_DONE_STATUS','Terminé')
ERROR=os.getenv('NOTION_ERROR_STATUS','Erreur')
BASE_URL=os.getenv('PUBLIC_BASE_URL','http://localhost:8000').rstrip('/')
processing=set()

def process_pending_pages(client, source_id, output_dir):
    pages=client.requested_pages(source_id,STATUS_PROP,REQUESTED)
    if pages: log.info('%d demande(s) d’export détectée(s)',len(pages))
    for page in pages:
        pid=page['id']
        if pid in processing: continue
        processing.add(pid)
        try:
            title=page_title(page); props=properties(page); blocks=extract_blocks(client,pid)
            safe=re.sub(r'[^a-zA-Z0-9_-]+','-',title).strip('-')[:45] or 'notion-page'
            filename=f'{safe}-{uuid.uuid4().hex[:10]}.pdf'
            generate_pdf(output_dir/filename,title,props,blocks)
            url=f'{BASE_URL}/pdf/{filename}'
            client.update_result(pid,STATUS_PROP,DONE,PDF_PROP,url)
            log.info('PDF créé pour %s : %s',title,url)
        except Exception:
            log.exception('Échec export page %s',pid)
            try: client.update_result(pid,STATUS_PROP,ERROR)
            except Exception: log.exception('Impossible de signaler le statut Erreur')
        finally: processing.discard(pid)
