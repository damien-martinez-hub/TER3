from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted, HRFlowable

def generate_pdf(path, title, props, blocks):
    s=getSampleStyleSheet()
    s.add(ParagraphStyle(name='NTitle',parent=s['Title'],fontSize=20,leading=25,spaceAfter=12))
    s.add(ParagraphStyle(name='NH1',parent=s['Heading1'],fontSize=16,leading=20,spaceBefore=10,spaceAfter=6))
    s.add(ParagraphStyle(name='NH2',parent=s['Heading2'],fontSize=13,leading=17,spaceBefore=8,spaceAfter=5))
    s.add(ParagraphStyle(name='NH3',parent=s['Heading3'],fontSize=11,leading=14,spaceBefore=6,spaceAfter=4))
    s.add(ParagraphStyle(name='NBody',parent=s['BodyText'],fontSize=9.5,leading=14,spaceAfter=6))
    s.add(ParagraphStyle(name='NQuote',parent=s['BodyText'],leftIndent=12,textColor=colors.grey,fontSize=9.5,leading=14))
    doc=SimpleDocTemplate(str(path),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=18*mm,bottomMargin=18*mm,title=title)
    story=[Paragraph(escape(title or 'Export Notion'),s['NTitle'])]
    if props:
        rows=[[Paragraph('<b>Propriété</b>',s['BodyText']),Paragraph('<b>Valeur</b>',s['BodyText'])]]
        rows += [[Paragraph(escape(str(k)),s['BodyText']),Paragraph(escape(str(v)),s['BodyText'])] for k,v in props]
        t=Table(rows,colWidths=[48*mm,112*mm],repeatRows=1)
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#EAECEF')),('GRID',(0,0),(-1,-1),.35,colors.lightgrey),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
        story += [t,Spacer(1,10)]
    story += [HRFlowable(width='100%',thickness=.5,color=colors.grey),Spacer(1,8)]
    for b in blocks:
        kind,text=b['type'],b['text']; depth=b.get('depth',0)
        if kind=='divider': story += [Spacer(1,4),HRFlowable(width='100%',thickness=.4),Spacer(1,6)]; continue
        if not text: continue
        safe=escape(text).replace('\n','<br/>')
        style={'heading_1':'NH1','heading_2':'NH2','heading_3':'NH3','quote':'NQuote'}.get(kind,'NBody')
        if kind=='code': story.append(Preformatted(text,s['Code']))
        else:
            prefix='• ' if kind=='bulleted_list_item' else ''
            story.append(Paragraph(('&nbsp;'*min(depth*4,16))+prefix+safe,s[style]))
    doc.build(story)
    return path
