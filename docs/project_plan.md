# Dual Cargo Risk Assessment - Project Plan

> **Version:** 1.0
> **Created:** 2026-01-08
> **Last Updated:** 2026-01-08
> **Author:** Claude Code

---

## Project Goal

**SCI 논문 출판을 위한 CO2/MeOH Dual-Cargo 시스템 위험성 평가**

### 연구 접근법: C+α Strategy
- Static Bayesian Network 기반
- 시나리오 기반 동적 요소
- 3가지 운전 모드 비교 (CO2 / MeOH / Changeover)

### 논문 제목 (Confirmed)
> "Bayesian Network-based Risk Assessment for Dual-Cargo (CO2/Methanol) Ship Systems: Comparative Analysis of Operational Modes and Barrier Dependencies"

---

## Phase Overview

| Phase | 내용 | 예상 산출물 | 상태 |
|-------|------|-----------|------|
| **Phase 1** | 설계 데이터 분석 | `docs/system_analysis.md` | **완료** |
| **Phase 2** | HAZID 개선 | `docs/enhanced_hazid.md` | **완료** |
| **Phase 3** | Bayesian Network 구축 | `docs/bayesian_model.md`, Python 코드 | **완료** |
| **Phase 4** | 시나리오/모드 분석 | `docs/scenario_analysis.md` | **완료** |
| **Phase 5** | SCI 논문 작성 | `paper/` 폴더 | 대기중 |

---

## Phase 1: Design Data Analysis (완료)

### 목표
- PFD, P&ID, 운전제어지침서 분석
- 설계 데이터 1회 분석 후 문서화 (재분석 방지)

### 산출물
- [x] `docs/system_analysis.md` (v2.0, 607 lines)

### 분석 완료 문서
| 문서 | 페이지 | 분석 상태 |
|------|--------|----------|
| 01. Overall PFD & FFD | 24 | ✅ 완료 |
| 03. 운전제어지침서 | 52 | ✅ 완료 |
| 06. P&ID Cargo Containment | 12 | ✅ 완료 |
| HAZID Worksheets (Excel) | - | ✅ 완료 |
| 02. Heat and Material Balance | 51 | ⏸ 필요시 분석 |

### 검증 필요 항목
`docs/system_analysis.md`에서 검증 필요:

1. **장비 사양 (Section 2)**
   - Cargo Tank: Type-C, 5,000m³ x 2, -28°C/15bar (CO2), -20°C/4bar (MeOH)
   - Deep Well Pump: 408.3 m³/h, 85kW
   - CO2 Vaporizer: 99,310 kW
   - MeOH Heater: 4,143 kW
   - N2 Generator: 1,000 m³/h

2. **운전 조건 (Section 5)**
   - LCO2 Loading: 12hr, 408 m³/h, -28°C, 15bar
   - MeOH Loading: 12hr, 408 m³/h, -20°C, 4bar
   - Voyage: 213.9 hr @ 15 knot

3. **LFSS 사양 (Section 9)**
   - Storage Tank: 1,458 m³
   - Service Tank: 54.56 m³
   - Main Engine: 10 bar, 30°C, 2,202 kg/h
   - Generator Engine: 13 bar, 30°C, 471 kg/h

4. **안전 파라미터 (Section 11)**
   - Cooldown Rate: 10°C/h max
   - Inerting: O2 ≤ 1%
   - Dew Point: ≤ -20°C

---

## Phase 2: HAZID Enhancement (대기중)

### 목표
- 기존 HAZID의 품질 개선 ("garbage in, garbage out" 문제 해결)
- 설계 데이터(P&ID, 운전지침서)를 활용한 시스템별 위험 식별
- 운전 모드별(CO2/MeOH/Changeover) 위험 구분

### 입력 데이터
- `docs/system_analysis.md` (설계 데이터 요약)
- `data/HAZID/HAZID_Worksheets_LCO2-Methanol Carrier.xlsx`
- 기존 Bow-Tie Diagrams (TE1.png, TE2.png, TE3.png)

### 상세 작업

#### 2.1 기존 HAZID 분석
- [ ] Node-1 (Cargo Handling System): 51개 항목 검토
- [ ] Node-2 (Cargo Tank): 31개 항목 검토
- [ ] 누락된 위험 식별 (설계 데이터 기반)

#### 2.2 운전 모드별 위험 분류
- [ ] CO2 모드 전용 위험 식별
- [ ] MeOH 모드 전용 위험 식별
- [ ] Changeover 모드 전용 위험 식별 (★ 핵심)

#### 2.3 배리어 개선
- [ ] P&ID 기반 실제 배리어 목록 작성
- [ ] 배리어별 PFD 값 할당 (문헌값 활용)
- [ ] Common Cause Failure 그룹 식별

#### 2.4 Bow-Tie 업데이트
- [ ] 새로운 Threat 추가
- [ ] 새로운 Barrier 추가
- [ ] 배리어 의존성 표시

### 산출물
- [ ] `docs/enhanced_hazid.md`
- [ ] 업데이트된 Bow-Tie 구조 (테이블 형식)

---

## Phase 3: Bayesian Network Construction (대기중)

### 목표
- 3개 Top Event에 대한 BN 모델 구축
- CPT (Conditional Probability Table) 구성
- 배리어 의존성 모델링 (CCF)

### 입력 데이터
- `docs/enhanced_hazid.md`
- 기존 LOPA 데이터 (`Quantitative_Risk_Analysis.xlsx`)
- 문헌 PFD 값

### 상세 작업

#### 3.1 BN 구조 설계
- [ ] TE1-BN: CO2 Containment Loss
  - Threat nodes 정의
  - Prevention barrier nodes 정의
  - Mitigation barrier nodes 정의
  - Consequence nodes 정의

- [ ] TE2-BN: MeOH Containment Loss
  - (동일 구조)

- [ ] TE3-BN: Cross-Contamination (★ 핵심)
  - Changeover 모드 전용 노드
  - 교차오염 경로 모델링

#### 3.2 CPT 구성
- [ ] Prior probability 설정 (Threat 발생 확률)
- [ ] Barrier PFD → Conditional probability 변환
- [ ] CCF (Common Cause Failure) 모델링
  - β-factor method 적용
  - 공통 배리어 그룹 정의

#### 3.3 Python 구현
- [ ] BN 구조 코드 (`src/bayesian_network.py`)
- [ ] CPT 계산 코드
- [ ] 추론(inference) 코드
- [ ] 시각화 코드

### 산출물
- [ ] `docs/bayesian_model.md` (BN 구조, CPT 문서)
- [ ] `src/bayesian_network.py` (Python 코드)
- [ ] BN 구조도 (그래프)

---

## Phase 4: Scenario & Mode Analysis (대기중)

### 목표
- 3개 시나리오에 대한 위험도 비교
- 3개 운전 모드에 대한 위험도 비교
- 민감도 분석 및 중요도 분석

### 상세 작업

#### 4.1 시나리오 분석
- [ ] Scenario 1: 신조선 상태 (baseline)
  - 모든 배리어 최적 PFD

- [ ] Scenario 2: 5년 운항 후
  - 배리어 열화율 적용 (문헌값)
  - PFD 증가 계산

- [ ] Scenario 3: 유지보수 지연
  - 특정 배리어 비가용 가정

#### 4.2 운전 모드 분석 (★ 핵심 Novelty)
- [ ] Mode A: CO2 운전 모드
  - TE1 위험도 계산
  - CO2 특유 위험 분석

- [ ] Mode B: MeOH 운전 모드
  - TE2 위험도 계산
  - MeOH 특유 위험 분석 (독성, 가연성)

- [ ] Mode C: Changeover 모드
  - TE3 위험도 계산
  - 교차오염 위험 정량화

#### 4.3 민감도/중요도 분석
- [ ] Sensitivity Analysis
  - 각 배리어의 Top Event 영향도

- [ ] Importance Measures
  - Birnbaum Importance
  - Fussell-Vesely Importance
  - Risk Achievement Worth (RAW)
  - Risk Reduction Worth (RRW)

#### 4.4 결과 시각화
- [ ] 모드별 위험도 비교 그래프
- [ ] 시나리오별 위험도 변화 그래프
- [ ] 배리어 중요도 순위 차트

### 산출물
- [ ] `docs/scenario_analysis.md`
- [ ] 비교 분석 표/그래프
- [ ] Python 분석 코드

---

## Phase 5: SCI Paper Writing (대기중)

### 목표
- Target Journal에 맞는 논문 작성
- AI 패턴 없는 학술적 문체
- 정량적 결과 중심

### Target Journals (우선순위)
1. Journal of Loss Prevention in the Process Industries (IF: 3.5)
2. Reliability Engineering & System Safety (IF: 5.0)
3. Process Safety and Environmental Protection (IF: 6.8)

### 상세 작업

#### 5.1 논문 구조 작성
- [ ] Abstract (structured)
- [ ] Introduction
  - Background
  - Literature review
  - Gap analysis
  - Research objectives
- [ ] System Description
  - Dual-cargo system configuration
  - Operating modes
- [ ] Methodology
  - HAZID process
  - Bow-Tie analysis
  - Bow-Tie to BN conversion
  - CCF modeling approach
- [ ] Results
  - BN structure
  - Mode comparison results
  - Scenario analysis results
  - Sensitivity analysis
- [ ] Discussion
  - Key findings
  - Practical implications
  - Limitations
- [ ] Conclusions
  - Summary
  - Recommendations

#### 5.2 Figure/Table 준비
- [ ] System schematic (PFD 기반)
- [ ] Bow-Tie diagrams
- [ ] BN structure diagrams
- [ ] Mode comparison charts
- [ ] Scenario analysis graphs
- [ ] Barrier importance ranking table

#### 5.3 문헌 인용
- [ ] Recent literature (2020-2025)
- [ ] CO2/MeOH carrier 관련 논문
- [ ] BN-based risk assessment 논문
- [ ] Maritime safety 논문

### 산출물
- [ ] `paper/main.md` (논문 본문)
- [ ] `paper/figures/` (그림 파일들)
- [ ] `paper/tables/` (표 파일들)
- [ ] `paper/references.bib` (참고문헌)

---

## File Structure (Expected)

```
D:\code\Dual_Cargo\
├── CLAUDE.md                           # 프로젝트 컨텍스트 (Claude Code용)
├── docs/
│   ├── project_plan.md                 # ★ 이 파일 (전체 계획)
│   ├── system_analysis.md              # Phase 1 산출물 (완료)
│   ├── enhanced_hazid.md               # Phase 2 산출물 (예정)
│   ├── bayesian_model.md               # Phase 3 산출물 (예정)
│   └── scenario_analysis.md            # Phase 4 산출물 (예정)
├── src/
│   ├── bayesian_network.py             # BN 구현 코드
│   ├── analysis.py                     # 분석 코드
│   └── visualization.py                # 시각화 코드
├── paper/
│   ├── main.md                         # 논문 본문
│   ├── figures/                        # 그림
│   ├── tables/                         # 표
│   └── references.bib                  # 참고문헌
├── data/
│   ├── HAZID/                          # 원본 HAZID 데이터
│   └── PFD_PID_Operation/              # 원본 설계 데이터
└── output/                             # 분석 결과 출력
```

---

## Progress Tracking

### 완료된 작업
- [x] Phase 1: 설계 데이터 분석
  - [x] PDF 분할 (운전제어지침서)
  - [x] 운전제어지침서 분석 (52 pages)
  - [x] system_analysis.md 작성 (v2.0)

### 현재 작업
- [ ] Phase 1 검증 대기중 (사용자 확인 필요)

### 다음 작업
- [ ] Phase 2: HAZID Enhancement

---

## Notes

### 제약 조건
1. 추가 데이터 없음 - 현재 보유 데이터만 사용
2. 모든 결과는 Claude Code가 도출
3. 문헌값 활용 필요 (PFD, 열화율 등)

### 핵심 Novelty
1. 세계 최초 CO2/MeOH Dual-Cargo 시스템 위험성 평가
2. 교차오염(Cross-Contamination) 위험의 정량적 분석
3. 운전 모드별 비교 분석 Framework
4. 배리어 의존성(Dependency) 모델링

---

**End of Document**
