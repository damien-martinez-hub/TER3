import os, requests
API='https://api.notion.com/v1'

class NotionAPIError(RuntimeError): pass

class NotionClient:
    def __init__(self, token):
        self.s=requests.Session()
        self.s.headers.update({'Authorization':f'Bearer {token}','Notion-Version':os.getenv('NOTION_VERSION','2025-09-03'),'Content-Type':'application/json'})
    def request(self, method, path, payload=None):
        r=self.s.request(method,API+path,json=payload,timeout=40)
        if not r.ok:
            try: detail=r.json().get('message',r.text)
            except ValueError: detail=r.text
            raise NotionAPIError(f'Notion API ({r.status_code}) : {detail}')
        return {} if r.status_code==204 else r.json()
    def requested_pages(self, source_id, prop, value):
        out=[]; cursor=None
        while True:
            body={'page_size':100,'filter':{'property':prop,'select':{'equals':value}}}
            if cursor: body['start_cursor']=cursor
            data=self.request('POST',f'/data_sources/{source_id}/query',body)
            out.extend(data.get('results',[]))
            if not data.get('has_more'): break
            cursor=data.get('next_cursor')
            if not cursor: break
        return out
    def children(self, block_id):
        out=[]; cursor=None
        while True:
            path=f'/blocks/{block_id}/children?page_size=100'
            if cursor: path += f'&start_cursor={cursor}'
            data=self.request('GET',path); out.extend(data.get('results',[]))
            if not data.get('has_more'): break
            cursor=data.get('next_cursor')
            if not cursor: break
        return out
    def update_result(self, page_id, status_prop, status, pdf_prop=None, pdf_url=None):
        props={status_prop:{'select':{'name':status}}}
        if pdf_prop and pdf_url is not None: props[pdf_prop]={'url':pdf_url}
        return self.request('PATCH',f'/pages/{page_id}',{'properties':props})
