# Enhanced HAZID Analysis

> **Version:** 1.0
> **Created:** 2026-01-08
> **Purpose:** HAZID 품질 개선 및 운전 모드별 위험 분류
> **Reference:** `docs/system_analysis.md`, 기존 HAZID Worksheets

---

## 1. Overview

### 1.1 Enhancement Objectives

기존 HAZID의 문제점:
1. 운전 모드별 구분 없음 (CO2/MeOH/Changeover)
2. P&ID 기반 실제 배리어 미반영
3. 교차오염 위험 상세 분석 부족
4. Bayesian Network 구축을 위한 구조화 부족

개선 방향:
1. **운전 모드별 위험 분류** (Mode A: CO2, Mode B: MeOH, Mode C: Changeover)
2. **P&ID 기반 배리어 목록** 작성
3. **Bow-Tie → BN 변환**을 위한 구조화
4. **Common Cause Failure (CCF)** 그룹 식별

### 1.2 Three Top Events

| Top Event | Description | Primary Mode |
|-----------|-------------|--------------|
| **TE1** | Loss of CO2 Containment | CO2 Mode |
| **TE2** | Loss of MeOH Containment | MeOH Mode |
| **TE3** | Cross-Contamination of MeOH/CO2 | Changeover Mode |

---

## 2. Operating Mode Classification

### 2.1 Mode A: CO2 Operation

**운전 조건:**
- Temperature: -28°C ~ -35°C
- Pressure: 11 ~ 15 bar
- Duration: Loading 12hr, Unloading 12hr, Voyage 213.9hr

**포함 작업:**
- LCO2 Loading (Pressurization)
- LCO2 Loading (BOG Return)
- CO2 Laden Voyage
- LCO2 Unloading
- CO2 Line Drain

**주요 위험:**
- 질식 (Asphyxiation): O2 displacement
- 저온화상 (Cryogenic burn): -28°C exposure
- 드라이아이스 형성 (Dry ice): Pressure drop → temperature drop
- 과압 (Overpressure): BOG accumulation

### 2.2 Mode B: MeOH Operation

**운전 조건:**
- Temperature: -20°C
- Pressure: 3 ~ 4 bar
- Duration: Loading 12hr, Unloading 12hr, Voyage 213.9hr

**포함 작업:**
- MeOH Loading
- MeOH Bunkering (LFSS)
- MeOH Laden Voyage
- MeOH Unloading
- MeOH Line Drain/Purging

**주요 위험:**
- 독성 (Toxicity): Inhalation, skin absorption
- 가연성 (Flammability): LEL 6%, invisible flame
- 해양오염 (Marine pollution)
- 저온 영향 (IBC Code는 상온 기준)

### 2.3 Mode C: Changeover Operation (★ Critical)

**운전 조건:**
- CO2 → MeOH: 배관 내 CO2 잔류 제거 필요
- MeOH → CO2: 배관 내 MeOH 잔류 제거 필요 (가연성/독성)
- Duration: T.B.D (Purging 시간)

**포함 작업:**
- CO2 Line Drain (CO2 → MeOH 전환 전)
- MeOH Line Drain/Purging (MeOH → CO2 전환 전)
- Sampling/Quality check
- Mode transition

**주요 위험 (★ Highest Risk):**
- **교차오염 (Cross-contamination)**: 잔류물 혼합
- **드라이아이스 형성**: MeOH 내 CO2 → 급격한 온도 저하
- **화학 반응**: CO2 + MeOH 혼합물 특성 변화
- **품질 이상**: 연료 품질 저하 (LFSS 영향)

---

## 3. Enhanced Threat Analysis

### 3.1 TE1: Loss of CO2 Containment

#### 3.1.1 Threats (Causes)

| ID | Threat | Mode | FI | Remark |
|----|--------|------|-----|--------|
| T1.1 | 매니폴드/배관 누출 (적하역) | CO2 | 2.5 | HAZID 1-2-1 |
| T1.2 | 플랜지/개스킷 실패 | CO2 | 2.0 | P&ID 기반 |
| T1.3 | Cargo hose 파손 | CO2 | 2.5 | HAZID 1-1-4, 1-1-5 |
| T1.4 | 펌프 seal 누출 | CO2 | 2.0 | P&ID 기반 |
| T1.5 | PSV 작동 (과압) | CO2 | 3.0 | HAZID 2-1-3 |
| T1.6 | Vent line 결빙/막힘 | CO2 | 3.0 | HAZID 1-2-7, 2-1-4 |
| T1.7 | 탱크 손상 (외부 충격) | CO2 | 2.5 | HAZID 2-1-1, 2-1-5 |
| T1.8 | Vaporizer/Heater 손상 | CO2 | 3.0 | HAZID 1-2-8 |
| T1.9 | 밸브 개방 실패 | CO2 | 2.0 | P&ID 기반 |
| T1.10 | 파이프라인 열응력 | CO2 | 2.5 | HAZID 1-2-15 |

#### 3.1.2 Prevention Barriers (Before Top Event)

| ID | Barrier | Type | PFD | CCF Group |
|----|---------|------|-----|-----------|
| PB1.1 | 적하역 전 Leak Test | Procedural | 0.1 | Human |
| PB1.2 | 압력 감시 (PT) + 알람 | Hardware | 0.01 | Instrumentation |
| PB1.3 | 온도 감시 (TT) + 알람 | Hardware | 0.01 | Instrumentation |
| PB1.4 | 레벨 감시 (LT) + 알람 | Hardware | 0.01 | Instrumentation |
| PB1.5 | ESD System (SSLCS) | Hardware | 0.01 | Control System |
| PB1.6 | PSV (과압 방지) | Hardware | 0.01 | Mechanical |
| PB1.7 | CO2 가스 감지기 | Hardware | 0.1 | Detection |
| PB1.8 | 정기 유지보수 | Procedural | 0.1 | Human |
| PB1.9 | Valve position monitoring (ZIO/ZIC) | Hardware | 0.01 | Instrumentation |

#### 3.1.3 Mitigation Barriers (After Top Event)

| ID | Barrier | Type | PFD | CCF Group |
|----|---------|------|-----|-----------|
| MB1.1 | ESD 작동 (누출 시) | Hardware | 0.01 | Control System |
| MB1.2 | 드립 트레이 | Hardware | 0.1 | Containment |
| MB1.3 | PPE 착용 | Procedural | 0.1 | Human |
| MB1.4 | 비상 샤워/세안 | Hardware | 0.1 | Human |
| MB1.5 | 비상 환기 | Hardware | 0.1 | HVAC |
| MB1.6 | 비상대응 절차 | Procedural | 0.1 | Human |
| MB1.7 | 가시가청 경보 | Hardware | 0.01 | Detection |

#### 3.1.4 Consequences

| ID | Consequence | SI(H) | SI(E) | SI(A) |
|----|-------------|-------|-------|-------|
| C1.1 | 인명 피해 (질식) | 3.5 | 0 | 0 |
| C1.2 | 인명 피해 (저온화상) | 2.5 | 0 | 0 |
| C1.3 | 장비 손상 (저온취성) | 0 | 0 | 3 |
| C1.4 | 인접 구역 오염 | 0 | 2 | 2 |
| C1.5 | 스팀라인 오염 (Vaporizer 파손) | 0 | 0 | 3 |

---

### 3.2 TE2: Loss of MeOH Containment

#### 3.2.1 Threats (Causes)

| ID | Threat | Mode | FI | Remark |
|----|--------|------|-----|--------|
| T2.1 | 매니폴드/배관 누출 (적하역) | MeOH | 2.5 | HAZID 1-2-3 |
| T2.2 | 플랜지/개스킷 실패 | MeOH | 2.0 | P&ID 기반 |
| T2.3 | Cargo hose 파손 | MeOH | 2.5 | HAZID 1-1-4 |
| T2.4 | 펌프 seal 누출 | MeOH | 2.0 | P&ID 기반 |
| T2.5 | PSV 작동 (과압) | MeOH | 2.0 | Lower pressure |
| T2.6 | MeOH Heater 손상 | MeOH | 3.0 | HAZID 1-2-9 |
| T2.7 | 탱크 손상 (외부 충격) | MeOH | 2.5 | HAZID 2-1-1 |
| T2.8 | 밸브 개방 실패 | MeOH | 2.0 | P&ID 기반 |
| T2.9 | 파이프라인 부식 | MeOH | 2.0 | HAZID 1-2-3c |
| T2.10 | 저온 MeOH 특성 미반영 | MeOH | 5.0 | HAZID 1-7-1 |

#### 3.2.2 Prevention Barriers (Before Top Event)

| ID | Barrier | Type | PFD | CCF Group |
|----|---------|------|-----|-----------|
| PB2.1 | 적하역 전 Leak Test | Procedural | 0.1 | Human |
| PB2.2 | 압력 감시 (PT) + 알람 | Hardware | 0.01 | Instrumentation |
| PB2.3 | 온도 감시 (TT) + 알람 | Hardware | 0.01 | Instrumentation |
| PB2.4 | 레벨 감시 (LT) + 알람 | Hardware | 0.01 | Instrumentation |
| PB2.5 | ESD System (SSLCS) | Hardware | 0.01 | Control System |
| PB2.6 | MeOH 가스 감지기 (가연성) | Hardware | 0.1 | Detection |
| PB2.7 | 정기 유지보수 | Procedural | 0.1 | Human |
| PB2.8 | MeOH 특수 도장 | Hardware | 0.01 | Material |
| PB2.9 | Valve position monitoring | Hardware | 0.01 | Instrumentation |

#### 3.2.3 Mitigation Barriers (After Top Event)

| ID | Barrier | Type | PFD | CCF Group |
|----|---------|------|-----|-----------|
| MB2.1 | ESD 작동 (누출 시) | Hardware | 0.01 | Control System |
| MB2.2 | 드립 트레이 | Hardware | 0.1 | Containment |
| MB2.3 | PPE 착용 | Procedural | 0.1 | Human |
| MB2.4 | Eye-wash/Emergency shower | Hardware | 0.1 | Human |
| MB2.5 | 비상 환기 | Hardware | 0.1 | HVAC |
| MB2.6 | 비상대응 절차 | Procedural | 0.1 | Human |
| MB2.7 | 데크폼 소화시스템 | Hardware | 0.1 | Fire |
| MB2.8 | 화재탐지 (무색 화염 대응) | Hardware | 0.1 | Fire |
| MB2.9 | 가시가청 경보 | Hardware | 0.01 | Detection |

#### 3.2.4 Consequences

| ID | Consequence | SI(H) | SI(E) | SI(A) |
|----|-------------|-------|-------|-------|
| C2.1 | 인명 피해 (독성) | 4 | 0 | 0 |
| C2.2 | 화재/폭발 | 4 | 2.5 | 4 |
| C2.3 | 장비 손상 | 0 | 0 | 3 |
| C2.4 | 해양오염 | 0 | 2 | 0 |
| C2.5 | 스팀라인 오염 (Heater 파손) | 0 | 0 | 3 |

---

### 3.3 TE3: Cross-Contamination (★ Critical)

#### 3.3.1 Threats (Causes)

| ID | Threat | Mode | FI | Remark |
|----|--------|------|-----|--------|
| T3.1 | 배관 내 CO2 잔류 (MeOH 적재 전) | Changeover | 4.5 | HAZID 1-2-2 |
| T3.2 | 배관 내 MeOH 잔류 (CO2 적재 전) | Changeover | 2.5 | HAZID 1-2-13 |
| T3.3 | 불완전 Purging | Changeover | 3.0 | P&ID 기반 |
| T3.4 | Sampling 실패 (품질 미확인) | Changeover | 3.5 | HAZID 1-2-10, 11 |
| T3.5 | 밸브 누출 (Cross-connection) | Changeover | 2.0 | P&ID 기반 |
| T3.6 | SIMOPs 간섭 | Changeover | 4.5 | HAZID 1-4-4 (★★★) |
| T3.7 | 절차서 미흡/미준수 | Changeover | 3.0 | Human Error |
| T3.8 | LFSS 경유 오염 | Changeover | 3.0 | Storage Tank 경유 |

#### 3.3.2 Prevention Barriers (Before Top Event)

| ID | Barrier | Type | PFD | CCF Group |
|----|---------|------|-----|-----------|
| PB3.1 | CO2 Line Drain 절차 | Procedural | 0.1 | Human |
| PB3.2 | MeOH Purging 절차 (CO2 gas) | Procedural | 0.1 | Human |
| PB3.3 | 품질 Sampling 절차 | Procedural | 0.1 | Human |
| PB3.4 | 밸브 Lineup 확인 | Procedural | 0.1 | Human |
| PB3.5 | SIMOPs 분석/절차 | Procedural | 0.1 | Human |
| PB3.6 | 가스 분석기 | Hardware | 0.1 | Detection |
| PB3.7 | 온도/압력 감시 | Hardware | 0.01 | Instrumentation |
| PB3.8 | Interlock (Mode 전환) | Hardware | 0.01 | Control System |

#### 3.3.3 Mitigation Barriers (After Top Event)

| ID | Barrier | Type | PFD | CCF Group |
|----|---------|------|-----|-----------|
| MB3.1 | 오염 화물 분리 처리 | Procedural | 0.1 | Human |
| MB3.2 | 비상 Purging | Procedural | 0.1 | Human |
| MB3.3 | 품질 이상 알람 | Hardware | 0.1 | Detection |
| MB3.4 | LFSS 격리 | Hardware | 0.01 | Control System |
| MB3.5 | 비상대응 절차 | Procedural | 0.1 | Human |

#### 3.3.4 Consequences

| ID | Consequence | SI(H) | SI(E) | SI(A) |
|----|-------------|-------|-------|-------|
| C3.1 | 화물 품질 저하 (경제적 손실) | 0 | 0 | 3.5 |
| C3.2 | 드라이아이스 형성 → 장비 손상 | 0 | 0 | 3 |
| C3.3 | LFSS 연료 품질 이상 → 엔진 트러블 | 2 | 0 | 4 |
| C3.4 | 혼합물 특성 변화 → 예측 불가 반응 | 2.5 | 2 | 3 |
| C3.5 | SIMOPs 간섭 → 복합사고 | 2 | 0 | 2.5 |

---

## 4. Common Cause Failure (CCF) Groups

### 4.1 CCF Group Definition

| Group | Components | β-factor | Remark |
|-------|------------|----------|--------|
| **Instrumentation** | PT, TT, LT, FT (동일 제조사) | 0.1 | 공통 전원, 동일 제조사 |
| **Control System** | ESD, SSLCS, Interlock | 0.05 | PLC 기반 공통 시스템 |
| **Detection** | Gas detector, Alarm | 0.1 | 공통 센서 기술 |
| **Human** | 절차, 점검, Sampling | 0.2 | 동일 운전원, 피로 |
| **Mechanical** | PSV, Valve | 0.05 | 동일 제조사, 환경 |
| **Containment** | Drip tray, Coating | 0.1 | 동일 재질 |
| **Fire** | 소화시스템, 화재탐지 | 0.1 | 공통 화재 조건 |
| **HVAC** | 환기 시스템 | 0.1 | 공통 전원 |

### 4.2 CCF Impact on Barrier Effectiveness

**예시: Instrumentation 그룹 실패**
- PT 실패 → 압력 이상 미감지
- TT 실패 → 온도 이상 미감지
- LT 실패 → 레벨 이상 미감지
- → ESD 미작동 가능성 증가

**예시: Human 그룹 실패**
- Leak Test 미흡 → 누출 미감지
- Sampling 미흡 → 오염 미감지
- SIMOPs 절차 미준수 → 간섭 사고
- → Changeover 모드에서 특히 위험

---

## 5. Bow-Tie Structure for BN Conversion

### 5.1 TE1: CO2 Containment Loss

```
                    Prevention Barriers          Top Event         Mitigation Barriers
                    ──────────────────           ─────────         ──────────────────
T1.1 ──┬── PB1.1 (Leak Test) ─────┐                               ┌── MB1.1 (ESD) ────┬── C1.1 (질식)
T1.2 ──┤── PB1.2 (PT+Alarm) ──────┤                               ├── MB1.2 (Drip) ───┤
T1.3 ──┤── PB1.5 (ESD) ───────────┼───────▶ TE1 ◀────────────────┼── MB1.3 (PPE) ────┼── C1.2 (저온화상)
T1.4 ──┤── PB1.6 (PSV) ───────────┤      (CO2 Loss)               ├── MB1.6 (절차) ───┤
T1.5 ──┤── PB1.7 (Detector) ──────┤                               └── MB1.7 (Alarm) ──┼── C1.3 (장비)
T1.6 ──┤                          │                                                    │
T1.7 ──┤                          │                                                    └── C1.5 (Steam)
T1.8 ──┴──────────────────────────┘
```

### 5.2 TE2: MeOH Containment Loss

```
                    Prevention Barriers          Top Event         Mitigation Barriers
                    ──────────────────           ─────────         ──────────────────
T2.1 ──┬── PB2.1 (Leak Test) ─────┐                               ┌── MB2.1 (ESD) ────┬── C2.1 (독성)
T2.2 ──┤── PB2.2 (PT+Alarm) ──────┤                               ├── MB2.2 (Drip) ───┤
T2.3 ──┤── PB2.5 (ESD) ───────────┼───────▶ TE2 ◀────────────────┼── MB2.3 (PPE) ────┼── C2.2 (화재)
T2.4 ──┤── PB2.6 (Detector) ──────┤      (MeOH Loss)              ├── MB2.7 (소화) ───┤
T2.5 ──┤── PB2.8 (Coating) ───────┤                               └── MB2.8 (탐지) ──┼── C2.3 (장비)
T2.6 ──┤                          │                                                    │
T2.10 ─┴──────────────────────────┘                                                    └── C2.4 (해양)
```

### 5.3 TE3: Cross-Contamination (★ Critical)

```
                    Prevention Barriers          Top Event         Mitigation Barriers
                    ──────────────────           ─────────         ──────────────────
T3.1 ──┬── PB3.1 (CO2 Drain) ─────┐                               ┌── MB3.1 (분리) ───┬── C3.1 (품질)
T3.2 ──┤── PB3.2 (MeOH Purge) ────┤                               ├── MB3.2 (Purge) ──┤
T3.3 ──┤── PB3.3 (Sampling) ──────┼───────▶ TE3 ◀────────────────┼── MB3.3 (Alarm) ──┼── C3.2 (장비)
T3.4 ──┤── PB3.4 (Lineup) ────────┤   (Cross-Contam)              ├── MB3.4 (LFSS) ───┤
T3.5 ──┤── PB3.5 (SIMOPs) ────────┤                               └── MB3.5 (절차) ──┼── C3.3 (Engine)
T3.6 ──┤── PB3.8 (Interlock) ─────┤                                                    │
T3.7 ──┤                          │                                                    └── C3.4 (반응)
T3.8 ──┴──────────────────────────┘
```

---

## 6. Risk Ranking by Mode

### 6.1 Mode Comparison Summary

| Mode | Top Event | Total Risk Index | Key Threats | Key Gaps |
|------|-----------|------------------|-------------|----------|
| **CO2** | TE1 | Medium | T1.6 (Vent icing), T1.8 (Vaporizer) | MB1.5 (Steam contamination) |
| **MeOH** | TE2 | Medium-High | T2.10 (저온 MeOH), T2.6 (Heater) | PB2.8 (저온 코팅) |
| **Changeover** | TE3 | **HIGH** | T3.1 (CO2 잔류), T3.6 (SIMOPs) | PB3.5 (SIMOPs 절차) |

### 6.2 Critical Findings

1. **TE3 (Cross-Contamination)이 가장 높은 위험**
   - T3.6 (SIMOPs 간섭): FI 4.5, 배리어 부족
   - T3.1 (CO2 잔류): FI 4.5, 절차적 배리어에 의존

2. **Prevention Barrier 공백**
   - TE1-T1.8 (Vaporizer 손상): Prevention barrier 없음 → PFD = 1.0
   - TE3-T3.6 (SIMOPs): 절차적 배리어만 존재 (Human CCF 영향)

3. **CCF 취약점**
   - Instrumentation 그룹: 공통 실패 시 ESD 미작동
   - Human 그룹: Changeover 모드에서 절차적 배리어 집중

---

## 7. Recommended Improvements

### 7.1 Design Recommendations

| ID | Recommendation | Target | Priority |
|----|---------------|--------|----------|
| R1 | Vaporizer leak detection 추가 | TE1-T1.8 | High |
| R2 | CO2/MeOH 자동 분석기 설치 | TE3-T3.3 | High |
| R3 | SIMOPs interlock 설계 | TE3-T3.6 | High |
| R4 | 저온 MeOH 특수 도장 검증 | TE2-T2.10 | Medium |
| R5 | Vent line 가열 시스템 | TE1-T1.6 | Medium |

### 7.2 Operational Recommendations

| ID | Recommendation | Target | Priority |
|----|---------------|--------|----------|
| O1 | Changeover 절차서 상세화 | TE3 전체 | High |
| O2 | SIMOPs 금지 구역/시간 정의 | TE3-T3.6 | High |
| O3 | 품질 Sampling 주기 강화 | TE3-T3.4 | Medium |
| O4 | Vaporizer/Heater 정기 점검 주기 단축 | TE1, TE2 | Medium |

---

## 8. Data for Bayesian Network

### 8.1 Node Summary

| Category | Count | Description |
|----------|-------|-------------|
| Top Events | 3 | TE1, TE2, TE3 |
| Threats | 28 | T1.1~T1.10, T2.1~T2.10, T3.1~T3.8 |
| Prevention Barriers | 26 | PB1.x, PB2.x, PB3.x |
| Mitigation Barriers | 21 | MB1.x, MB2.x, MB3.x |
| Consequences | 15 | C1.x, C2.x, C3.x |
| **Total Nodes** | **93** | |

### 8.2 CCF Dependencies

| CCF Group | Affected Barriers | Impact |
|-----------|------------------|--------|
| Instrumentation | PB1.2-4, PB2.2-4, PB3.7 | High |
| Control System | PB1.5, PB2.5, PB3.8, MB1.1, MB2.1, MB3.4 | Critical |
| Human | PB1.1,8, PB2.1,7, PB3.1-5, MB1.6, MB2.6, MB3.1-2,5 | High |
| Detection | PB1.7, PB2.6, PB3.6, MB1.7, MB2.9, MB3.3 | Medium |

### 8.3 Prior Probability Sources

| Parameter | Source | Remark |
|-----------|--------|--------|
| Threat FI | HAZID Workshop | Expert judgment |
| Barrier PFD | IEC 61511 / OREDA | Industry standard |
| CCF β-factor | IEC 61508 | 0.05~0.2 |
| Consequence SI | HAZID Workshop | Expert judgment |

---

## 9. Document References

| Document | Section | Usage |
|----------|---------|-------|
| HAZID Worksheets | Node-1, Node-2 | Original hazard list |
| system_analysis.md | Section 4, 6 | Instrumentation, Safety systems |
| P&ID Cargo Containment | All | Barrier identification |
| 운전제어지침서 | Section 3-4 | Operating procedures |

---

**End of Document**

---

**Next Steps:**
1. Phase 3: Bayesian Network 구축 (`docs/bayesian_model.md`)
2. CPT (Conditional Probability Table) 계산
3. Python 코드 구현 (`src/bayesian_network.py`)
