# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

def rgb(r, g, b):
    return RGBColor(r, g, b)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

blank_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(blank_layout)

# Title bar
title_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.8))
title_box.fill.solid()
title_box.fill.fore_color.rgb = rgb(0, 51, 102)
title_box.line.fill.background()

title_tf = title_box.text_frame
title_tf.paragraphs[0].text = "Executive Summary: LCO2/MeOH 이종 화물 시스템 정량적 위험성 분석"
title_tf.paragraphs[0].font.size = Pt(26)
title_tf.paragraphs[0].font.bold = True
title_tf.paragraphs[0].font.color.rgb = rgb(255, 255, 255)
title_tf.paragraphs[0].alignment = PP_ALIGN.CENTER

# ========== Row 1: Three columns ==========

# Left column - Analysis Overview
left_box = slide.shapes.add_textbox(Inches(0.2), Inches(0.95), Inches(4.0), Inches(2.0))
tf = left_box.text_frame
tf.word_wrap = True

p = tf.paragraphs[0]
p.text = "분석 개요"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = rgb(0, 51, 102)

items = [
    "대상: LCO2/MeOH 이종 화물 시스템",
    "방법: Bow-Tie + LOPA 정량화",
    "기준: CCPS, IMO FSA, IEC 61511",
    "Top Events: CO2누출, MeOH누출, 교차오염",
    "총 시나리오: 20개"
]
for item in items:
    p = tf.add_paragraph()
    p.text = "• " + item
    p.font.size = Pt(10)
    p.space_before = Pt(1)

# Center - ALARP Results
center_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.4), Inches(0.95), Inches(4.5), Inches(2.0))
center_box.fill.solid()
center_box.fill.fore_color.rgb = rgb(240, 248, 255)
center_box.line.color.rgb = rgb(0, 51, 102)

ctf = center_box.text_frame
ctf.word_wrap = True
p = ctf.paragraphs[0]
p.text = "ALARP 평가 결과"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = rgb(0, 51, 102)
p.alignment = PP_ALIGN.CENTER

results = [
    ("Intolerable (>10^-3)", "2개 (10%)", rgb(192, 0, 0)),
    ("ALARP (10^-6~10^-3)", "7개 (35%)", rgb(255, 153, 0)),
    ("Acceptable (<10^-6)", "11개 (55%)", rgb(0, 128, 0))
]
for label, value, color in results:
    p = ctf.add_paragraph()
    p.text = f"{label}: {value}"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = color
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(4)

# Right column - Quantitative Risk (NEW!)
right_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.1), Inches(0.95), Inches(4.0), Inches(2.0))
right_box.fill.solid()
right_box.fill.fore_color.rgb = rgb(255, 250, 230)
right_box.line.color.rgb = rgb(200, 150, 0)

rtf = right_box.text_frame
rtf.word_wrap = True
p = rtf.paragraphs[0]
p.text = "최종 정량적 위험도"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = rgb(150, 100, 0)
p.alignment = PP_ALIGN.CENTER

p = rtf.add_paragraph()
p.text = "총 PLL: 5.44E-03 명/년"
p.font.size = Pt(11)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER
p.space_before = Pt(6)

p = rtf.add_paragraph()
p.text = "(약 184년에 1명 사망)"
p.font.size = Pt(9)
p.font.italic = True
p.alignment = PP_ALIGN.CENTER

p = rtf.add_paragraph()
p.text = "총 Risk: $54,400/년"
p.font.size = Pt(11)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER
p.space_before = Pt(6)

p = rtf.add_paragraph()
p.text = "(약 7,300만원/년)"
p.font.size = Pt(9)
p.font.italic = True
p.alignment = PP_ALIGN.CENTER

# ========== Row 2: Risk Contribution (NEW!) ==========

contrib_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.2), Inches(3.1), Inches(4.0), Inches(1.5))
contrib_box.fill.solid()
contrib_box.fill.fore_color.rgb = rgb(255, 235, 235)
contrib_box.line.color.rgb = rgb(192, 0, 0)

ctf2 = contrib_box.text_frame
ctf2.word_wrap = True
p = ctf2.paragraphs[0]
p.text = "위험도 기여 분석"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = rgb(192, 0, 0)

contribs = [
    "TE1 CO2 누출: $3,400 (6.3%)",
    "TE2 MeOH 누출: $120 (0.2%)",
    "TE3 교차오염: $50,900 (93.5%)"
]
for item in contribs:
    p = ctf2.add_paragraph()
    p.text = item
    p.font.size = Pt(10)
    p.space_before = Pt(2)

p = ctf2.add_paragraph()
p.text = "* TE3가 전체의 93.5% 차지!"
p.font.size = Pt(9)
p.font.bold = True
p.font.color.rgb = rgb(192, 0, 0)
p.space_before = Pt(4)

# Intolerable Scenarios
intol_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.4), Inches(3.1), Inches(4.5), Inches(1.5))
intol_box.fill.solid()
intol_box.fill.fore_color.rgb = rgb(255, 230, 230)
intol_box.line.color.rgb = rgb(192, 0, 0)

itf = intol_box.text_frame
itf.word_wrap = True
p = itf.paragraphs[0]
p.text = "Intolerable 시나리오 (즉시 조치)"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = rgb(192, 0, 0)

scenarios = [
    "TE1-S8: Vaporizer -> 스팀라인 (MCF 3E-03)",
    "  -> 역류방지밸브, 모니터링 설치",
    "TE3-S3: SIMOPs 간섭 사고 (MCF 5E-03)",
    "  -> SIMOPs 금지/통제 절차 수립"
]
for item in scenarios:
    p = itf.add_paragraph()
    p.text = item
    p.font.size = Pt(9)
    p.space_before = Pt(1)

# Key Findings
find_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.1), Inches(3.1), Inches(4.0), Inches(1.5))
find_box.fill.solid()
find_box.fill.fore_color.rgb = rgb(230, 245, 255)
find_box.line.color.rgb = rgb(0, 100, 180)

ftf = find_box.text_frame
ftf.word_wrap = True
p = ftf.paragraphs[0]
p.text = "핵심 발견사항"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = rgb(0, 80, 150)

findings = [
    "이종 화물 교차운용 고유 위험 존재",
    "TE3-S3(SIMOPs)가 Risk 92% 기여",
    "Vaporizer 배리어 부재 (PFD=1.0)",
    "절차적 배리어만으로는 한계"
]
for item in findings:
    p = ftf.add_paragraph()
    p.text = "> " + item
    p.font.size = Pt(9)
    p.space_before = Pt(1)

# ========== Row 3: Recommendations ==========

rec_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.2), Inches(4.75), Inches(6.3), Inches(1.4))
rec_box.fill.solid()
rec_box.fill.fore_color.rgb = rgb(230, 255, 230)
rec_box.line.color.rgb = rgb(0, 128, 0)

rtf2 = rec_box.text_frame
rtf2.word_wrap = True
p = rtf2.paragraphs[0]
p.text = "권고사항 우선순위"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = rgb(0, 100, 0)

recs = [
    "[즉시] Intolerable 2개 시나리오 해소 (설계변경/절차수립)",
    "[단기] Drain/Purging 자동화, IGC/IBC Gap 분석 완료",
    "[중기] Gas Dispersion Study, IR 무색화염 감지기 설치"
]
for item in recs:
    p = rtf2.add_paragraph()
    p.text = item
    p.font.size = Pt(10)
    p.space_before = Pt(3)

# Next Steps
next_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.7), Inches(4.75), Inches(6.4), Inches(1.4))
next_box.fill.solid()
next_box.fill.fore_color.rgb = rgb(240, 240, 255)
next_box.line.color.rgb = rgb(100, 100, 180)

ntf = next_box.text_frame
ntf.word_wrap = True
p = ntf.paragraphs[0]
p.text = "향후 조치"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = rgb(60, 60, 140)

nexts = [
    "1. Intolerable 시나리오 해소 -> ALARP 이하로 저감",
    "2. Gas Dispersion Study, IGC/IBC Gap 분석 수행",
    "3. 상세설계 완료 후 HAZOP Study 수행",
    "4. 운용단계 배리어 유지관리 프로그램 수립"
]
for item in nexts:
    p = ntf.add_paragraph()
    p.text = item
    p.font.size = Pt(9)
    p.space_before = Pt(2)

# ========== Footer ==========
footer = slide.shapes.add_textbox(Inches(0), Inches(6.3), Inches(13.333), Inches(0.6))
ftf = footer.text_frame
p = ftf.paragraphs[0]
p.text = "QRA-DUAL-CARGO-001-ES | 2025.12 | Bow-Tie + LOPA 정량적 위험성 분석"
p.font.size = Pt(9)
p.font.color.rgb = rgb(128, 128, 128)
p.alignment = PP_ALIGN.CENTER

p = ftf.add_paragraph()
p.text = "총 PLL: 5.44E-03 명/년 | 총 Risk: $54,400/년 | TE3(교차오염) 93.5% 기여"
p.font.size = Pt(10)
p.font.bold = True
p.font.color.rgb = rgb(192, 0, 0)
p.alignment = PP_ALIGN.CENTER

prs.save('Executive_Summary.pptx')
print("Executive_Summary.pptx updated with quantitative risk data!")
