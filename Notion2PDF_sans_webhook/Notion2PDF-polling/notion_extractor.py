def rich_text(items):
    return ''.join(x.get('plain_text','') for x in (items or []))

def page_title(page):
    for prop in page.get('properties',{}).values():
        if prop.get('type')=='title': return rich_text(prop.get('title')) or 'Page sans titre'
    return 'Page sans titre'

def properties(page):
    result=[]
    for name,p in page.get('properties',{}).items():
        kind=p.get('type'); value=''
        if kind=='title': value=rich_text(p.get('title'))
        elif kind=='rich_text': value=rich_text(p.get('rich_text'))
        elif kind=='select': value=(p.get('select') or {}).get('name','')
        elif kind=='status': value=(p.get('status') or {}).get('name','')
        elif kind=='multi_select': value=', '.join(x.get('name','') for x in p.get('multi_select',[]))
        elif kind=='date':
            d=p.get('date') or {}; value=d.get('start','') + ((' → '+d['end']) if d.get('end') else '')
        elif kind=='checkbox': value='Oui' if p.get('checkbox') else 'Non'
        elif kind in ('number','url','email','phone_number'): value=p.get(kind) or ''
        elif kind=='people': value=', '.join(x.get('name','Utilisateur') for x in p.get('people',[]))
        elif kind=='relation': value=f"{len(p.get('relation',[]))} élément(s) lié(s)"
        elif kind in ('created_time','last_edited_time'): value=p.get(kind,'')
        elif kind=='files': value=', '.join(x.get('name','Fichier') for x in p.get('files',[]))
        if value not in ('',None): result.append((name,str(value)))
    return result

def block_text(block):
    kind=block.get('type',''); d=block.get(kind,{})
    if kind in ('paragraph','heading_1','heading_2','heading_3','bulleted_list_item','numbered_list_item','quote','callout','to_do','toggle'):
        text=rich_text(d.get('rich_text',[]))
        if kind=='to_do': text=('☑ ' if d.get('checked') else '☐ ')+text
        return kind,text
    if kind=='code': return kind,rich_text(d.get('rich_text',[]))
    if kind=='divider': return kind,''
    if kind=='bookmark': return 'paragraph',d.get('url','')
    if kind in ('image','file','pdf'):
        f=d.get('file') or d.get('external') or {}
        return 'paragraph',rich_text(d.get('caption',[])) or f.get('url','[Fichier]')
    if kind=='child_page': return 'heading_2',d.get('title','Sous-page')
    return 'paragraph',''

def extract_blocks(client, block_id, depth=0, max_depth=6):
    if depth>max_depth: return []
    out=[]
    for b in client.children(block_id):
        kind,text=block_text(b)
        if text or kind=='divider': out.append({'type':kind,'text':text,'depth':depth})
        if b.get('has_children'): out.extend(extract_blocks(client,b['id'],depth+1,max_depth))
    return out
