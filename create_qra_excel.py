# -*- coding: utf-8 -*-
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

wb = Workbook()

# Styles
header_fill = PatternFill(start_color="003366", end_color="003366", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF")
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)
intol_fill = PatternFill(start_color="FFCCCC", end_color="FFCCCC", fill_type="solid")
alarp_fill = PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")
accept_fill = PatternFill(start_color="CCFFCC", end_color="CCFFCC", fill_type="solid")

# SI to quantitative mapping (interpolated for half values)
si_to_pf = {1: 0.0001, 1.5: 0.0003, 2: 0.001, 2.5: 0.003, 3: 0.01, 3.5: 0.03, 4: 0.1, 4.5: 0.3, 5: 1.0}
si_to_n = {1: 0.001, 1.5: 0.003, 2: 0.01, 2.5: 0.03, 3: 0.1, 3.5: 0.3, 4: 1.0, 4.5: 3.0, 5: 10.0}
si_to_cost = {1: 0.01, 1.5: 0.03, 2: 0.1, 2.5: 0.3, 3: 1.0, 3.5: 3.0, 4: 10.0, 4.5: 30.0, 5: 100.0}

# ========================================
# Sheet 1: SI 정량화 기준표
# ========================================
ws1 = wb.active
ws1.title = "SI_정량화_기준"

si_headers = ["SI", "분류", "인명 피해 정의", "사망확률(PF)", "예상사망자(N)", "재산피해 정의", "손실액(M$)"]
si_data = [
    [1, "Slight", "경미한 부상 (응급처치)", 0.0001, 0.001, "경미한 손상 (즉시 수리)", 0.01],
    [2, "Minor", "경상 (외래 치료)", 0.001, 0.01, "국부 손상 (현장 수리)", 0.1],
    [3, "Major", "중상 (입원/영구장애)", 0.01, 0.1, "심각한 손상 (외부지원)", 1.0],
    [4, "Critical", "1인 사망 또는 다수 중상", 0.1, 1.0, "광범위 손상 (운용불가)", 10.0],
    [5, "Catastrophic", "다수 사망", 1.0, 10.0, "전손", 100.0],
]

ws1.cell(row=1, column=1, value="SI 정량화 기준표 (Severity Index Quantification)").font = Font(bold=True, size=14)
ws1.merge_cells('A1:G1')

for col_idx, header in enumerate(si_headers, 1):
    cell = ws1.cell(row=3, column=col_idx, value=header)
    cell.fill = header_fill
    cell.font = header_font
    cell.border = thin_border
    cell.alignment = Alignment(horizontal='center')

for row_idx, row_data in enumerate(si_data, 4):
    for col_idx, value in enumerate(row_data, 1):
        cell = ws1.cell(row=row_idx, column=col_idx, value=value)
        cell.border = thin_border
        cell.alignment = Alignment(horizontal='center')

ws1.cell(row=10, column=1, value="참고: IMO FSA Guidelines, CCPS QRA Guidelines 기반")
ws1.cell(row=11, column=1, value="PF = Probability of Fatality (사망 확률)")
ws1.cell(row=12, column=1, value="N = Expected number of fatalities (예상 사망자 수)")
ws1.cell(row=13, column=1, value="M$ = Million USD (백만 달러)")

for col in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
    ws1.column_dimensions[col].width = 25

# ========================================
# Scenario Data
# ========================================
te1_scenarios = [
    ["TE1-S1", "배관/밸브에서 LCO2 누출", 2.5, 0.050, 0.01, "인명 피해 (질식/저온화상)", 3.5, 0.001],
    ["TE1-S2", "배관/밸브에서 LCO2 누출", 2.5, 0.050, 0.01, "장비 손상 (취성 파괴)", 3.0, 0.001],
    ["TE1-S3", "외부충격/파손", 2.5, 0.050, 0.001, "인명 피해 (질식/저온화상)", 3.5, 0.001],
    ["TE1-S4", "파이프라인 Icing", 3.0, 0.030, 0.1, "장비 손상 (취성 파괴)", 3.0, 0.01],
    ["TE1-S5", "Vent Line 막힘/동결", 3.0, 0.030, 0.001, "탱크/장비 과압 손상", 3.0, 0.01],
    ["TE1-S6", "열전환기/BOG 과압", 3.0, 0.030, 0.0001, "대기중 CO2 방출", 3.5, 0.01],
    ["TE1-S7", "기관실에서 화재", 2.0, 0.005, 0.01, "탱크/장비 과압 손상", 3.0, 0.01],
    ["TE1-S8", "CO2 Vaporizer 손상", 3.0, 0.030, 1.0, "스팀라인 오염", 3.0, 0.1],
]

te2_scenarios = [
    ["TE2-S1", "배관/밸브에서 MeOH 누출", 2.5, 0.050, 0.01, "인명 피해 (독성 흡입)", 4.0, 0.001],
    ["TE2-S2", "배관/밸브에서 MeOH 누출", 2.5, 0.050, 0.01, "화재/폭발", 4.0, 0.01],
    ["TE2-S3", "외부충격/파손", 2.5, 0.050, 0.001, "인명 피해 (독성 노출)", 4.0, 0.001],
    ["TE2-S4", "Vent Line 막힘", 3.0, 0.030, 0.001, "탱크 과압 손상", 3.0, 0.01],
    ["TE2-S5", "MeOH Heater 손상", 3.0, 0.030, 0.1, "기관실 MeOH 누출", 3.5, 0.01],
    ["TE2-S6", "기관실에서 화재", 2.0, 0.005, 0.01, "MeOH 화재 확산", 4.5, 0.01],
    ["TE2-S7", "선체 손상/사고", 2.0, 0.005, 0.01, "해양 오염", 3.5, 0.1],
]

te3_scenarios = [
    ["TE3-S1", "배관 잔존물 -> CO2 혼입", 3.0, 0.030, 0.1, "제품 품질 저하/반응", 3.0, 0.1],
    ["TE3-S2", "IGC/IBC Code 차이", 3.5, 0.050, 0.1, "규정 위반/승인 거부", 2.0, 1.0],
    ["TE3-S3", "SIMOPs 간섭", 4.0, 0.100, 0.1, "동시작업 사고", 4.0, 0.5],
    ["TE3-S4", "불순물 혼입", 3.0, 0.030, 0.1, "화물 품질 저하", 2.5, 0.1],
    ["TE3-S5", "온도차에 의한 드라이아이싱", 3.0, 0.030, 0.1, "배관 막힘/손상", 3.0, 0.1],
]

def create_risk_sheet(ws, sheet_name, scenarios):
    headers = ["시나리오", "Threat", "FI", "IEF(/yr)", "PFD_prev", "Consequence", "SI", "PFD_mit",
               "MCF(/yr)", "PF", "N", "Cost(M$)", "PLL(/yr)", "Risk($M/yr)", "ALARP"]

    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.fill = header_fill
        cell.font = header_font
        cell.border = thin_border
        cell.alignment = Alignment(horizontal='center')

    results = []
    for row_idx, scenario in enumerate(scenarios, 2):
        sid, threat, fi, ief, pfd_prev, conseq, si, pfd_mit = scenario
        mcf = ief * pfd_prev * pfd_mit
        pf = si_to_pf.get(si, 0.01)
        n = si_to_n.get(si, 0.1)
        cost = si_to_cost.get(si, 1.0)
        pll = mcf * n
        risk_cost = mcf * cost

        if mcf > 1e-3:
            alarp = "Intolerable"
            fill = intol_fill
        elif mcf > 1e-6:
            alarp = "ALARP"
            fill = alarp_fill
        else:
            alarp = "Acceptable"
            fill = accept_fill

        row_data = [sid, threat, fi, ief, pfd_prev, conseq, si, pfd_mit, mcf, pf, n, cost, pll, risk_cost, alarp]
        results.append([sid, conseq, si, mcf, pll, risk_cost, alarp])

        for col_idx, value in enumerate(row_data, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.border = thin_border
            if col_idx in [9, 13, 14]:
                cell.number_format = '0.00E+00'
            cell.fill = fill

    # Column widths
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 28
    ws.column_dimensions['C'].width = 6
    ws.column_dimensions['D'].width = 10
    ws.column_dimensions['E'].width = 10
    ws.column_dimensions['F'].width = 28
    ws.column_dimensions['G'].width = 6
    ws.column_dimensions['H'].width = 10
    ws.column_dimensions['I'].width = 12
    ws.column_dimensions['J'].width = 8
    ws.column_dimensions['K'].width = 8
    ws.column_dimensions['L'].width = 12
    ws.column_dimensions['M'].width = 12
    ws.column_dimensions['N'].width = 14
    ws.column_dimensions['O'].width = 12

    return results

# Create TE sheets
ws2 = wb.create_sheet("TE1_Risk_계산")
te1_results = create_risk_sheet(ws2, "TE1", te1_scenarios)

ws3 = wb.create_sheet("TE2_Risk_계산")
te2_results = create_risk_sheet(ws3, "TE2", te2_scenarios)

ws4 = wb.create_sheet("TE3_Risk_계산")
te3_results = create_risk_sheet(ws4, "TE3", te3_scenarios)

# ========================================
# Sheet 5: 종합 위험도 요약
# ========================================
ws5 = wb.create_sheet("종합_위험도_요약")

all_results = []
for r in te1_results:
    all_results.append(["TE1: CO2 누출"] + r)
for r in te2_results:
    all_results.append(["TE2: MeOH 누출"] + r)
for r in te3_results:
    all_results.append(["TE3: 교차오염"] + r)

# Sort by Risk descending
all_results.sort(key=lambda x: x[6], reverse=True)

headers5 = ["순위", "Top Event", "시나리오", "결과", "SI", "MCF(/yr)", "PLL(/yr)", "Risk($M/yr)", "ALARP"]

for col_idx, header in enumerate(headers5, 1):
    cell = ws5.cell(row=1, column=col_idx, value=header)
    cell.fill = header_fill
    cell.font = header_font
    cell.border = thin_border

for row_idx, res in enumerate(all_results, 2):
    te, sid, conseq, si, mcf, pll, risk_cost, alarp = res
    row_data = [row_idx-1, te, sid, conseq, si, mcf, pll, risk_cost, alarp]

    if alarp == "Intolerable":
        fill = intol_fill
    elif alarp == "ALARP":
        fill = alarp_fill
    else:
        fill = accept_fill

    for col_idx, value in enumerate(row_data, 1):
        cell = ws5.cell(row=row_idx, column=col_idx, value=value)
        cell.border = thin_border
        if col_idx in [6, 7, 8]:
            cell.number_format = '0.00E+00'
        cell.fill = fill

# Summary
total_pll = sum([r[5] for r in all_results])
total_risk = sum([r[6] for r in all_results])

row = len(all_results) + 4
ws5.cell(row=row, column=1, value="=== 최종 정량적 위험도 ===").font = Font(bold=True, size=12)
ws5.merge_cells(f'A{row}:I{row}')

row += 2
ws5.cell(row=row, column=1, value="총 PLL (Potential Loss of Life):").font = Font(bold=True)
ws5.cell(row=row, column=4, value=total_pll).number_format = '0.00E+00'
ws5.cell(row=row, column=5, value="명/년")

row += 1
ws5.cell(row=row, column=1, value="총 Financial Risk:").font = Font(bold=True)
ws5.cell(row=row, column=4, value=total_risk).number_format = '0.00E+00'
ws5.cell(row=row, column=5, value="M$/년")

row += 1
ws5.cell(row=row, column=1, value="연간 예상 손실액:").font = Font(bold=True)
ws5.cell(row=row, column=4, value=f"${total_risk*1000000:,.0f}")
ws5.cell(row=row, column=5, value="/년")

row += 2
ws5.cell(row=row, column=1, value="ALARP 평가 요약:").font = Font(bold=True)
intol_count = len([r for r in all_results if r[7] == "Intolerable"])
alarp_count = len([r for r in all_results if r[7] == "ALARP"])
accept_count = len([r for r in all_results if r[7] == "Acceptable"])

row += 1
ws5.cell(row=row, column=1, value=f"  - Intolerable: {intol_count}개 ({intol_count/len(all_results)*100:.0f}%)")
ws5.cell(row=row, column=1).fill = intol_fill

row += 1
ws5.cell(row=row, column=1, value=f"  - ALARP: {alarp_count}개 ({alarp_count/len(all_results)*100:.0f}%)")
ws5.cell(row=row, column=1).fill = alarp_fill

row += 1
ws5.cell(row=row, column=1, value=f"  - Acceptable: {accept_count}개 ({accept_count/len(all_results)*100:.0f}%)")
ws5.cell(row=row, column=1).fill = accept_fill

ws5.column_dimensions['A'].width = 8
ws5.column_dimensions['B'].width = 18
ws5.column_dimensions['C'].width = 12
ws5.column_dimensions['D'].width = 28
ws5.column_dimensions['E'].width = 8
ws5.column_dimensions['F'].width = 12
ws5.column_dimensions['G'].width = 12
ws5.column_dimensions['H'].width = 14
ws5.column_dimensions['I'].width = 12

wb.save('Quantitative_Risk_Analysis.xlsx')
print("Quantitative_Risk_Analysis.xlsx created!")
print(f"\n=== Final Quantitative Risk Summary ===")
print(f"Total scenarios: {len(all_results)}")
print(f"Total PLL: {total_pll:.2E} fatalities/year")
print(f"Total Risk: ${total_risk:.4f}M/year = ${total_risk*1000000:,.0f}/year")
print(f"\nALARP: Intolerable={intol_count}, ALARP={alarp_count}, Acceptable={accept_count}")
print(f"\nTop 5 Risk scenarios:")
for i, r in enumerate(all_results[:5], 1):
    print(f"  {i}. {r[1]} - {r[2]}: Risk=${r[6]:.2E}M/yr [{r[7]}]")
