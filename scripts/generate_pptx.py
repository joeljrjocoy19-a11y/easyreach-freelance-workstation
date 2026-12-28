#!/usr/bin/env python3
"""Generate an editable PowerPoint deck from a JSON slide manifest.

Usage:
  python scripts/generate_pptx.py slides.json output.pptx
Optional: --theme navy|red|green|purple --author "EasyReach Digital Studio"

Manifest example:
{
  "title": "Company Profile",
  "subtitle": "Sample company",
  "author": "EasyReach Digital Studio",
  "slides": [
    {"type":"title","title":"Company Profile","subtitle":"Sample company"},
    {"type":"content","title":"Who We Are","bullets":["Founded in 2020","Serving local clients"]},
    {"type":"two_column","title":"Our Services","left_title":"Core","left":["Consulting"],"right_title":"Additional","right":["Training"]},
    {"type":"table","title":"Milestones","headers":["Year","Milestone"],"rows":[["2020","Founded"]]},
    {"type":"chart","title":"Annual Revenue","chart_type":"column","categories":["2023","2024"],"series":[{"name":"Revenue","values":[10,15]}]},
    {"type":"image","title":"Our Work","image":"assets/project.jpg","caption":"Approved image caption"},
    {"type":"quote","title":"Our Promise","quote":"Quality and clarity in every project."}
  ]
}

All text and native PowerPoint tables/charts remain editable. Images are embedded.
The generator does not add native PowerPoint animations or transitions.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

THEMES = {
    "navy": ("17243C","3157B7","EAF0FA","FFFFFF","263247"),
    "red": ("641E2B","C74343","FCEEEF","FFFFFF","3C2730"),
    "green": ("173D35","27866D","EAF5F0","FFFFFF","263B35"),
    "purple": ("30234F","7657B7","F1EDFA","FFFFFF","302B3C"),
}
W, H = Inches(13.333), Inches(7.5)

def rgb(hex_value):
    return RGBColor.from_string(hex_value.lstrip("#").upper())

def set_background(slide, color):
    fill=slide.background.fill; fill.solid(); fill.fore_color.rgb=rgb(color)

def add_text(slide, text, x, y, w, h, size=18, color="263247", bold=False, align=PP_ALIGN.LEFT, font="Aptos", margin=0.06):
    box=slide.shapes.add_textbox(x,y,w,h)
    tf=box.text_frame; tf.clear(); tf.word_wrap=True
    tf.margin_left=tf.margin_right=Inches(margin)
    tf.margin_top=tf.margin_bottom=Inches(margin)
    p=tf.paragraphs[0]; p.alignment=align
    run=p.add_run(); run.text=str(text)
    run.font.name=font; run.font.size=Pt(size); run.font.bold=bold; run.font.color.rgb=rgb(color)
    return box

def add_header(slide, title, theme):
    dark, accent, pale, white, ink=theme
    band=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,W,Inches(.16))
    band.fill.solid(); band.fill.fore_color.rgb=rgb(accent); band.line.fill.background()
    add_text(slide,title, Inches(.65), Inches(.48), Inches(12), Inches(.75), 27,dark,True)
    rule=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(.68), Inches(1.28), Inches(1.0), Inches(.045))
    rule.fill.solid(); rule.fill.fore_color.rgb=rgb(accent); rule.line.fill.background()

def add_footer(slide, number, theme):
    dark, accent, pale, white, ink=theme
    add_text(slide,"EASYREACH DIGITAL STUDIO", Inches(.65), Inches(7.12), Inches(5), Inches(.18),8,"68738A",True)
    add_text(slide,str(number), Inches(12.2), Inches(7.1), Inches(.45), Inches(.2),9,"68738A",False,PP_ALIGN.RIGHT)

def add_bullets(slide, items, x, y, w, h, theme, size=20):
    dark, accent, pale, white, ink=theme
    box=slide.shapes.add_textbox(x,y,w,h); tf=box.text_frame; tf.clear(); tf.word_wrap=True
    tf.margin_left=Inches(.08); tf.margin_right=Inches(.08); tf.margin_top=Inches(.06)
    for i,item in enumerate(items):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.text=str(item); p.level=0; p.font.name="Aptos"; p.font.size=Pt(size); p.font.color.rgb=rgb(ink); p.space_after=Pt(14)
        pPr=p._p.get_or_add_pPr()
        from pptx.oxml.xmlchemy import OxmlElement
        from pptx.oxml.ns import qn
        bullet=OxmlElement("a:buChar"); bullet.set("char","•"); pPr.insert(0,bullet)
    return box

def add_content_slide(prs, data, theme, number):
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_background(slide,theme[3]); add_header(slide,data.get("title",""),theme)
    body=data.get("body")
    if body: add_text(slide,body, Inches(.8), Inches(1.65), Inches(11.7), Inches(1.0),19,theme[4])
    bullets=data.get("bullets",[])
    if bullets: add_bullets(slide,bullets, Inches(.9), Inches(2.05 if body else 1.65), Inches(11.4), Inches(4.7),theme,data.get("font_size",20))
    add_footer(slide,number,theme); return slide

def build(manifest, output, theme_name="navy", author=None):
    data=json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(data.get("slides"),list) or not data["slides"]:
        raise ValueError("Manifest must contain a non-empty 'slides' array.")
    theme=THEMES[theme_name]; prs=Presentation(); prs.slide_width=W; prs.slide_height=H
    prs.core_properties.title=data.get("title","EasyReach Presentation")
    prs.core_properties.author=author or data.get("author","EasyReach Digital Studio")
    prs.core_properties.subject="Generated from approved project presentation content"
    for number,item in enumerate(data["slides"],1):
        kind=item.get("type","content")
        if kind=="title":
            slide=prs.slides.add_slide(prs.slide_layouts[6]); set_background(slide,theme[0])
            stripe=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(.85), Inches(1.45), Inches(.12), Inches(4.1))
            stripe.fill.solid(); stripe.fill.fore_color.rgb=rgb(theme[1]); stripe.line.fill.background()
            add_text(slide,item.get("eyebrow","EASYREACH DIGITAL STUDIO"), Inches(1.25), Inches(1.55), Inches(10.7), Inches(.4),12,theme[2],True)
            add_text(slide,item.get("title",data.get("title","Presentation")), Inches(1.2), Inches(2.25), Inches(10.8), Inches(1.55),34,theme[3],True)
            add_text(slide,item.get("subtitle",data.get("subtitle","")), Inches(1.25), Inches(4.0), Inches(10.5), Inches(.9),19,theme[2])
            add_text(slide,str(number), Inches(12.2), Inches(7.1), Inches(.45), Inches(.2),9,theme[2],False,PP_ALIGN.RIGHT)
        elif kind=="section":
            slide=prs.slides.add_slide(prs.slide_layouts[6]); set_background(slide,theme[0])
            add_text(slide,item.get("eyebrow","SECTION"), Inches(.9), Inches(2.2), Inches(10.8), Inches(.4),12,theme[2],True)
            add_text(slide,item.get("title",""), Inches(.9), Inches(2.8), Inches(11.3), Inches(1.3),32,theme[3],True)
            add_text(slide,item.get("subtitle",""), Inches(.95), Inches(4.25), Inches(10.5), Inches(.8),17,theme[2])
            add_text(slide,str(number), Inches(12.2), Inches(7.1), Inches(.45), Inches(.2),9,theme[2],False,PP_ALIGN.RIGHT)
        elif kind=="content": add_content_slide(prs,item,theme,number)
        elif kind=="two_column":
            slide=prs.slides.add_slide(prs.slide_layouts[6]); set_background(slide,theme[3]); add_header(slide,item.get("title",""),theme)
            for x,key,titlekey in [(Inches(.8),"left","left_title"),(Inches(6.85),"right","right_title")]:
                card=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,x,Inches(1.65),Inches(5.65),Inches(4.85))
                card.fill.solid(); card.fill.fore_color.rgb=rgb(theme[2]); card.line.color.rgb=rgb("E0E6F0")
                add_text(slide,item.get(titlekey,""),x+Inches(.25),Inches(1.95),Inches(5.1),Inches(.55),19,theme[1],True)
                add_bullets(slide,item.get(key,[]),x+Inches(.25),Inches(2.65),Inches(5.1),Inches(3.5),theme,17)
            add_footer(slide,number,theme)
        elif kind=="quote":
            slide=prs.slides.add_slide(prs.slide_layouts[6]); set_background(slide,theme[2]); add_header(slide,item.get("title",""),theme)
            add_text(slide,"“", Inches(1.1), Inches(1.8), Inches(1), Inches(1.1),54,theme[1],True)
            add_text(slide,item.get("quote",""), Inches(1.6), Inches(2.55), Inches(10.2), Inches(2.0),27,theme[0],True)
            add_text(slide,item.get("attribution",""), Inches(1.7), Inches(4.85), Inches(9.8), Inches(.5),14,theme[4])
            add_footer(slide,number,theme)
        elif kind=="table":
            slide=prs.slides.add_slide(prs.slide_layouts[6]); set_background(slide,theme[3]); add_header(slide,item.get("title",""),theme)
            headers=item.get("headers",[]); rows=item.get("rows",[])
            if not headers: raise ValueError(f"Slide {number}: table requires headers.")
            shape=slide.shapes.add_table(len(rows)+1,len(headers), Inches(.8), Inches(1.75), Inches(11.75), Inches(4.9)); table=shape.table
            for ri,row in enumerate([headers]+rows):
                for ci in range(len(headers)):
                    cell=table.cell(ri,ci); cell.text=str(row[ci]) if ci<len(row) else ""
                    cell.margin_left=Inches(.09); cell.margin_right=Inches(.09)
                    cell.fill.solid(); cell.fill.fore_color.rgb=rgb(theme[0] if ri==0 else ("F3F6FB" if ri%2==0 else "FFFFFF"))
                    cell.vertical_anchor=MSO_ANCHOR.MIDDLE
                    for p in cell.text_frame.paragraphs:
                        p.font.name="Aptos"; p.font.size=Pt(13); p.font.bold=(ri==0); p.font.color.rgb=rgb("FFFFFF" if ri==0 else theme[4])
            add_footer(slide,number,theme)
        elif kind=="chart":
            slide=prs.slides.add_slide(prs.slide_layouts[6]); set_background(slide,theme[3]); add_header(slide,item.get("title",""),theme)
            chart_data=CategoryChartData(); chart_data.categories=item.get("categories",[])
            for series in item.get("series",[]): chart_data.add_series(series["name"],series["values"])
            chart_types={"column":XL_CHART_TYPE.COLUMN_CLUSTERED,"bar":XL_CHART_TYPE.BAR_CLUSTERED,"line":XL_CHART_TYPE.LINE,"pie":XL_CHART_TYPE.PIE}
            chart_type=chart_types.get(item.get("chart_type","column"))
            if chart_type is None: raise ValueError(f"Slide {number}: unsupported chart_type.")
            chart=slide.shapes.add_chart(chart_type, Inches(1), Inches(1.65), Inches(11.2), Inches(4.95), chart_data).chart
            chart.has_legend=len(item.get("series",[]))>1
            if chart.has_legend: chart.legend.position=XL_LEGEND_POSITION.BOTTOM
            if item.get("chart_type")!="pie":
                chart.value_axis.has_major_gridlines=True
                chart.value_axis.tick_labels.font.size=Pt(11)
                chart.category_axis.tick_labels.font.size=Pt(11)
            add_footer(slide,number,theme)
        elif kind=="image":
            slide=prs.slides.add_slide(prs.slide_layouts[6]); set_background(slide,theme[3]); add_header(slide,item.get("title",""),theme)
            image=Path(item.get("image",""))
            if not image.is_absolute(): image=manifest.parent/image
            if not image.is_file(): raise FileNotFoundError(f"Slide {number}: image file not found: {image}")
            slide.shapes.add_picture(str(image), Inches(1.1), Inches(1.65), width=Inches(11.1), height=Inches(4.75))
            if item.get("caption"): add_text(slide,item["caption"], Inches(1.1), Inches(6.48), Inches(11.1), Inches(.35),11,theme[4])
            add_footer(slide,number,theme)
        else: raise ValueError(f"Slide {number}: unsupported slide type '{kind}'")
    output.parent.mkdir(parents=True,exist_ok=True); prs.save(output)
    return len(prs.slides),output.stat().st_size

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest",type=Path); ap.add_argument("output",type=Path)
    ap.add_argument("--theme",choices=THEMES,default="navy"); ap.add_argument("--author")
    args=ap.parse_args()
    if not args.manifest.is_file(): ap.error(f"Manifest not found: {args.manifest}")
    count,size=build(args.manifest,args.output,args.theme,args.author)
    print(f"Created {args.output} ({count} slides; {size} bytes; theme={args.theme})")
if __name__=="__main__": main()
