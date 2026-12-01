import asyncio, logging, os
from contextlib import asynccontextmanager
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from notion_client import NotionClient
from worker import process_pending_pages

load_dotenv()
logging.basicConfig(level=os.getenv('LOG_LEVEL','INFO'), format='%(asctime)s [%(levelname)s] %(name)s: %(message)s')
log = logging.getLogger('notion2pdf')
OUT = Path(os.getenv('OUTPUT_DIR','generated_pdfs'))
OUT.mkdir(parents=True, exist_ok=True)
TOKEN = os.getenv('NOTION_TOKEN','').strip()
SOURCE_ID = os.getenv('NOTION_DATA_SOURCE_ID','').strip()
INTERVAL = int(os.getenv('POLL_INTERVAL_SECONDS','30'))

async def poll():
    if not TOKEN or not SOURCE_ID:
        log.error('Renseigne NOTION_TOKEN et NOTION_DATA_SOURCE_ID dans .env')
        return
    client = NotionClient(TOKEN)
    log.info('Surveillance Notion démarrée, intervalle=%ss', INTERVAL)
    while True:
        try:
            await asyncio.to_thread(process_pending_pages, client, SOURCE_ID, OUT)
        except Exception:
            log.exception('Erreur pendant la vérification Notion')
        await asyncio.sleep(INTERVAL)

@asynccontextmanager
async def lifespan(app):
    task = asyncio.create_task(poll())
    yield
    task.cancel()
    try: await task
    except asyncio.CancelledError: pass

app = FastAPI(title='Notion2PDF', lifespan=lifespan)
app.mount('/pdf', StaticFiles(directory=str(OUT)), name='pdf')

@app.get('/')
def health():
    return {'application':'Notion2PDF','status':'running','configured':bool(TOKEN and SOURCE_ID),'poll_interval_seconds':INTERVAL}
