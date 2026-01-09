# Dual Cargo Risk Assessment Project

## Project Overview

**Subject:** Risk assessment of LCO2 (Liquid CO2) and Methanol (MeOH) dual-cargo ship system
**Focus:** Cargo system hazards (not ship-level hazards)
**Goal:** SCI academic paper publication

---

## Current Status

### Completed Work
- HAZID worksheets and reports (Node 1: Cargo Handling System, Node 2: Cargo Tank)
- 3 Top Events identified:
  - TE1: Loss of CO2 Containment
  - TE2: Loss of MeOH Containment
  - TE3: Cross Contamination of MeOH/CO2
- Bow-Tie Diagrams for all 3 Top Events (TE1.png, TE2.png, TE3.png)
- LOPA-based Quantitative Risk Analysis (20 scenarios)
- Executive Summary and QRA report documents

### Known Issues
- HAZID quality needs improvement ("garbage in, garbage out")
- Design data (PFD, P&ID) not fully utilized
- Need more system-specific threat/barrier identification

---

## Data Structure

```
D:\code\Dual_Cargo\
├── data/
│   ├── HAZID/
│   │   ├── HAZID_Worksheets_LCO2-Methanol Carrier.xlsx
│   │   ├── KR-HSE-HAZD-RPT-118K_Rev.0_이종화물(LCO2, MeOH) 적하역시스템.pdf
│   │   └── KR-HSE-HAZD-RPT-119K_Rev.0_이종화물(LCO2, MeOH) 탱크.pdf
│   └── PFD_PID_Operation/
│       ├── 01. 이종화물 실선용(인증용)_Overall PFD & FFD_GNU.pdf
│       ├── 02. 이종화물 실선용(인증용)_Heat and Material balance_GNU.pdf
│       ├── 03. 이종화물 실선용(인증용)__운전제어지침서_GNU.pdf
│       ├── 04.이종화물 실선용(인증용)_ LFSS Overall PFD & FFD_GNU.pdf
│       ├── 05. 이종화물 실선용(인증용) P&ID LFSS_GNU.pdf
│       └── 06. 이종화물 실선용(인증용) P&ID Cargo Containment_GNU.pdf
├── docs/                          # (To be created) Analysis documentation
│   ├── system_analysis.md         # PFD/P&ID analysis results
│   ├── enhanced_hazid.md          # Improved HAZID
│   └── bayesian_model.md          # BN model documentation
├── TE1.png, TE2.png, TE3.png      # Bow-Tie diagrams
├── Quantitative_Risk_Analysis.xlsx
├── 정량적_위험성_분석_보고서.md
└── Executive_Summary.md
```

---

## Design Documents Summary

**IMPORTANT:** PDF files should be analyzed ONCE and documented in `docs/system_analysis.md`.

### Documents to Analyze (One-time)
1. **01. Overall PFD & FFD** - Process flow, main equipment
2. **02. Heat and Material Balance** - Operating conditions, flow rates
3. **03. 운전제어지침서** - Control logic, safety interlocks
4. **04. LFSS Overall PFD & FFD** - Liquefied Fuel Supply System
5. **05. P&ID LFSS** - Detailed instrumentation for fuel system
6. **06. P&ID Cargo Containment** - Detailed instrumentation for cargo

### Key Information to Extract
- Equipment list and specifications
- Piping configuration and valve types
- Instrumentation (sensors, controllers, alarms)
- Safety interlocks and ESD logic
- Operating conditions (T, P, flow) for both CO2 and MeOH modes
- Material compatibility considerations

---

## Research Direction (CONFIRMED)

### Selected Approach: Enhanced Static BN + Scenario Analysis (C+α Strategy)

**핵심 전략:** 순수 Static BN(C)도 아니고 순수 Dynamic BN(D)도 아닌,
"Static BN 기반 + 시나리오 기반 동적 요소 + 3가지 운전 모드 비교" 접근법

```
┌─────────────────────────────────────────────────────────────────────────┐
│                   CONFIRMED RESEARCH FRAMEWORK                          │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Layer 1: Static Bayesian Network 기반 분석                              │
│  ─────────────────────────────────────────────                          │
│  • Bow-Tie → BN 구조 변환 (3개 Top Event 각각)                           │
│  • CPT(Conditional Probability Table) 구성                              │
│  • 배리어 의존성 모델링 (Common Cause Failure)                           │
│  • 민감도 분석 (Sensitivity Analysis)                                   │
│  • 중요도 분석 (Importance Measures)                                    │
│                                                                         │
│  Layer 2: Scenario-based 동적 분석                                       │
│  ─────────────────────────────────────────────                          │
│  • Scenario 1: 신조선 상태 (배리어 최상, PFD 최소)                        │
│  • Scenario 2: 5년 운항 후 (배리어 열화, PFD 증가 가정)                   │
│  • Scenario 3: 유지보수 지연 시 (배리어 성능 저하)                        │
│  → 시간 의존성을 이산적 시나리오로 단순화하여 표현                        │
│                                                                         │
│  Layer 3: 운전 모드별 비교 분석 (★ 핵심 Novelty)                         │
│  ─────────────────────────────────────────────                          │
│  • Mode A: CO2 운전 모드 위험도                                          │
│  • Mode B: MeOH 운전 모드 위험도                                         │
│  • Mode C: Changeover (전환) 모드 위험도 ← 교차오염 핵심                  │
│  → Dual-Cargo 시스템 고유의 차별화 포인트                                │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Why This Approach (C+α)?

| 고려사항 | Option C (Static BN) | Option D (Dynamic BN) | **C+α (Selected)** |
|----------|---------------------|----------------------|-------------------|
| 학술적 가치 | 중상 | 상 | **상** |
| 실현 가능성 | 높음 | 중 (데이터 필요) | **높음** |
| 추가 데이터 필요 | 없음 | 많음 (열화율 등) | **없음** |
| Novelty | 중 | 상 | **상** (3모드 비교) |
| Claude Code 완전 수행 | ✓ | △ | **✓** |

### Novelty Points (논문 기여점)

1. **세계 최초 CO2/MeOH Dual-Cargo 시스템 위험성 평가**
   - 기존 연구: 단일 화물 (LNG, LPG, CO2 only, MeOH only)
   - 본 연구: 이종 화물 교차 운용 시스템

2. **교차오염(Cross-Contamination) 위험의 정량적 분석**
   - 현재 분석에서 TE3가 전체 위험의 93.5% 차지
   - Changeover 모드의 고유 위험 정량화

3. **운전 모드별 비교 분석 Framework**
   - CO2 모드 vs MeOH 모드 vs Changeover 모드
   - 각 모드에서의 배리어 효과성 비교

4. **배리어 의존성(Dependency) 모델링**
   - Common Cause Failure 반영
   - 배리어 간 상관관계 정량화

### Paper Title (Confirmed)

**Primary:**
> "Bayesian Network-based Risk Assessment for Dual-Cargo (CO2/Methanol) Ship Systems: Comparative Analysis of Operational Modes and Barrier Dependencies"

**Alternative:**
> "Quantitative Risk Assessment of Cross-Contamination Hazards in CO2/Methanol Dual-Cargo Carriers Using Bow-Tie-Bayesian Approach"

### Key Deliverables

1. **Bayesian Network Models** (3개, 각 Top Event별)
   - TE1-BN: CO2 Containment Loss
   - TE2-BN: MeOH Containment Loss
   - TE3-BN: Cross-Contamination (★ 핵심)

2. **비교 분석 결과**
   - 운전 모드별 위험도 비교 표/그래프
   - 시나리오별 위험도 변화 분석
   - 배리어 중요도 순위

3. **Python 코드**
   - BN 구축 및 계산 (pgmpy 또는 자체 구현)
   - 시각화 코드
   - 민감도 분석 코드

### Constraints (제약 조건)

- **추가 데이터 없음**: 현재 보유 데이터만으로 분석 완료해야 함
- **모든 결과는 Claude Code가 도출**: 사용자 추가 입력 없음
- **문헌값 활용**: 배리어 PFD, 열화율 등은 문헌 인용으로 정당화

---

## Target Journals (Potential)

| Journal | IF | Scope Fit | Notes |
|---------|-----|-----------|-------|
| Journal of Loss Prevention in the Process Industries | 3.5 | High | QRA, process safety |
| Reliability Engineering & System Safety | 5.0 | High | BN, risk assessment |
| Ocean Engineering | 4.6 | Medium | Maritime systems |
| Safety Science | 4.7 | Medium | Safety management |
| Process Safety and Environmental Protection | 6.8 | High | Chemical safety |

---

## Writing Guidelines for SCI Paper

### Style Requirements
- Avoid AI-like patterns (no "This paper presents...", "Furthermore,", "Moreover,")
- Use active voice where appropriate
- Be specific and quantitative, not vague
- Cite recent literature (2020-2025) appropriately
- Follow target journal's formatting strictly

### Structure (Typical)
1. Abstract (structured: background, method, results, conclusion)
2. Introduction (gap analysis, research objectives)
3. System Description
4. Methodology (Bow-Tie, BN construction, data sources)
5. Results and Discussion
6. Conclusions and Recommendations

---

## Key Terminology

| Term | Korean | Description |
|------|--------|-------------|
| Dual-Cargo | 이종 화물 | Two different cargoes in same containment |
| Cross-Contamination | 교차 오염 | Mixing of residual CO2/MeOH |
| Bow-Tie Diagram | 보우타이 다이어그램 | Risk visualization tool |
| Bayesian Network (BN) | 베이지안 네트워크 | Probabilistic graphical model |
| LOPA | 방호계층분석 | Layer of Protection Analysis |
| MCF | 완화된 결과 빈도 | Mitigated Consequence Frequency |
| PFD (failure) | 요구시 실패 확률 | Probability of Failure on Demand |
| IGC Code | 국제가스운반선코드 | For CO2 (liquefied gas) |
| IBC Code | 국제화학물질운반선코드 | For MeOH (chemical) |
| SIMOPs | 동시작업 | Simultaneous Operations |

---

## Task Phases (Updated for C+α Strategy)

### Phase 1: Design Data Analysis (PDF 1회 철저 분석)
- [ ] Analyze all 6 PDF documents (one-time, thorough)
- [ ] Document in `docs/system_analysis.md`
- [ ] Extract:
  - Equipment list and specifications
  - Piping configuration (line numbers, sizes)
  - Valve list (types, locations)
  - Instrumentation (sensors, controllers, alarms)
  - Safety interlocks and ESD logic
  - Operating conditions per mode (CO2/MeOH)
- [ ] **절대 PDF 재분석 하지 않도록 완벽히 문서화**

### Phase 2: HAZID Enhancement
- [ ] Review existing HAZID with design data
- [ ] Add system-specific failure modes from P&ID
- [ ] Improve barrier identification with actual safety systems
- [ ] **운전 모드별 위험 요소 구분** (CO2/MeOH/Changeover)
- [ ] Document in `docs/enhanced_hazid.md`

### Phase 3: Bayesian Network Construction
- [ ] **Layer 1: Static BN 구축**
  - [ ] Bow-Tie → BN 구조 변환 (TE1, TE2, TE3)
  - [ ] CPT(Conditional Probability Table) 구성
  - [ ] 기존 LOPA PFD 값 활용
- [ ] **Layer 2: 배리어 의존성 모델링**
  - [ ] Common Cause Failure (CCF) 식별
  - [ ] 배리어 간 조건부 확률 설정
- [ ] **Layer 3: 분석 수행**
  - [ ] Prior probability 계산
  - [ ] 민감도 분석 (Sensitivity)
  - [ ] 중요도 분석 (Importance Measures)
- [ ] Python 코드 작성 (pgmpy 또는 자체 구현)
- [ ] Document in `docs/bayesian_model.md`

### Phase 4: Scenario & Mode Analysis
- [ ] **시나리오 분석**
  - [ ] Scenario 1: 신조선 (baseline)
  - [ ] Scenario 2: 5년 운항 후 (열화 가정)
  - [ ] Scenario 3: 유지보수 지연
- [ ] **운전 모드별 분석** (★ 핵심)
  - [ ] Mode A: CO2 운전 모드
  - [ ] Mode B: MeOH 운전 모드
  - [ ] Mode C: Changeover 모드
- [ ] 비교 표/그래프 생성
- [ ] Document in `docs/scenario_analysis.md`

### Phase 5: Paper Writing
- [ ] Select target journal (권고: JLPPI 또는 RESS)
- [ ] Draft paper sections:
  - [ ] Abstract
  - [ ] Introduction (gap analysis)
  - [ ] System Description
  - [ ] Methodology (BT-BN conversion, CCF modeling)
  - [ ] Results (mode comparison, sensitivity)
  - [ ] Discussion
  - [ ] Conclusions
- [ ] Create figures and tables
- [ ] **Academic style review** (no AI patterns)
- [ ] Final document in `paper/` folder

---

## Critical Findings from Current Analysis

1. **Intolerable Scenarios (2)**
   - TE1-S8: Vaporizer damage → Steam line contamination (MCF: 3.0E-03)
   - TE3-S3: SIMOPs interference → Accident (MCF: 5.0E-03)

2. **Risk Distribution**
   - TE3 (Cross-contamination) contributes **93.5%** of total risk
   - TE3-S3 (SIMOPs) alone accounts for **92%** of total financial risk

3. **Barrier Gaps**
   - TE1-S8: No prevention barrier (PFD = 1.0)
   - TE3-S3: Both prevention and mitigation barriers inadequate

---

## Notes for Claude Code

- When analyzing PDFs, extract ALL relevant information in one pass
- Create comprehensive documentation to avoid re-reading
- Focus on cargo system, not ship-level concerns
- Consider dual-mode operation (CO2 mode vs MeOH mode)
- Pay attention to changeover procedures (cross-contamination risk)
- Use Korean technical terms where appropriate in documents
- English for paper, Korean for internal documentation
