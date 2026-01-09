# Bayesian Network Model for Dual Cargo Risk Assessment

> **Version:** 1.0
> **Created:** 2026-01-08
> **Purpose:** Bow-Tie to BN Conversion 및 CPT 정의
> **Reference:** `docs/enhanced_hazid.md`

---

## 1. Bayesian Network Overview

### 1.1 BN Approach

**Bow-Tie → BN 변환 전략:**
1. Threat nodes → Root nodes (Prior probability)
2. Prevention Barriers → Intermediate nodes (Conditional probability)
3. Top Event → Central node
4. Mitigation Barriers → Intermediate nodes (after TE)
5. Consequences → Leaf nodes (Final probability)

### 1.2 BN Structure Summary

| Model | Nodes | Edges | Key Feature |
|-------|-------|-------|-------------|
| TE1-BN | 32 | 45 | CO2 mode hazards |
| TE2-BN | 33 | 47 | MeOH mode hazards |
| TE3-BN | 29 | 38 | Changeover mode (★Critical) |

---

## 2. TE1-BN: CO2 Containment Loss

### 2.1 Network Structure

```
Layer 1: Threats (Root Nodes)
┌──────────────────────────────────────────────────────────────────────────┐
│  T1.1    T1.2    T1.3    T1.4    T1.5    T1.6    T1.7    T1.8    T1.9   │
│   │       │       │       │       │       │       │       │       │     │
│   ▼       ▼       ▼       ▼       ▼       ▼       ▼       ▼       ▼     │
└──────────────────────────────────────────────────────────────────────────┘
                              │
Layer 2: Prevention Barriers  │
┌──────────────────────────────────────────────────────────────────────────┐
│                              │                                            │
│  ┌─────────┐  ┌─────────┐   │   ┌─────────┐  ┌─────────┐                │
│  │ PB1.1   │  │ PB1.2   │   │   │ PB1.5   │  │ PB1.6   │                │
│  │Leak Test│  │PT+Alarm │   ▼   │  ESD    │  │  PSV    │                │
│  └────┬────┘  └────┬────┘   │   └────┬────┘  └────┬────┘                │
│       │            │        │        │            │                      │
│       └────────────┴────────┼────────┴────────────┘                      │
│                             │                                            │
└─────────────────────────────┼────────────────────────────────────────────┘
                              │
Layer 3: Top Event            │
┌─────────────────────────────▼────────────────────────────────────────────┐
│                         ┌───────┐                                        │
│                         │  TE1  │                                        │
│                         │ CO2   │                                        │
│                         │ Loss  │                                        │
│                         └───┬───┘                                        │
└─────────────────────────────┼────────────────────────────────────────────┘
                              │
Layer 4: Mitigation Barriers  │
┌─────────────────────────────┼────────────────────────────────────────────┐
│       ┌─────────────────────┼─────────────────────┐                      │
│       │         │           │           │         │                      │
│  ┌────▼────┐ ┌──▼───┐ ┌─────▼────┐ ┌────▼───┐ ┌──▼───┐                  │
│  │ MB1.1   │ │MB1.2 │ │  MB1.3   │ │ MB1.6  │ │MB1.7 │                  │
│  │  ESD    │ │ Drip │ │   PPE    │ │ 절차   │ │Alarm │                  │
│  └────┬────┘ └──┬───┘ └────┬─────┘ └────┬───┘ └──┬───┘                  │
│       │         │          │            │        │                       │
└───────┼─────────┼──────────┼────────────┼────────┼───────────────────────┘
        │         │          │            │        │
Layer 5: Consequences         │
┌───────▼─────────▼──────────▼────────────▼────────▼───────────────────────┐
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐            │
│  │  C1.1   │ │  C1.2   │ │  C1.3   │ │  C1.4   │ │  C1.5   │            │
│  │ 질식    │ │ 저온화상 │ │ 장비손상 │ │인접오염 │ │Steam오염│            │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘            │
└──────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Node Definitions

#### 2.2.1 Threat Nodes (Prior Probability)

| Node | Description | Prior P | Source |
|------|-------------|---------|--------|
| T1.1 | 매니폴드/배관 누출 | 2.5E-3/yr | FI=2.5 → λ=2.5E-3 |
| T1.2 | 플랜지/개스킷 실패 | 1.0E-3/yr | OREDA |
| T1.3 | Cargo hose 파손 | 2.5E-3/yr | FI=2.5 |
| T1.4 | 펌프 seal 누출 | 1.0E-3/yr | OREDA |
| T1.5 | PSV 작동 (과압) | 5.0E-3/yr | FI=3.0 |
| T1.6 | Vent line 결빙 | 5.0E-3/yr | FI=3.0 |
| T1.7 | 탱크 손상 (외부) | 2.5E-3/yr | FI=2.5 |
| T1.8 | Vaporizer 손상 | 5.0E-3/yr | FI=3.0 |
| T1.9 | 밸브 개방 실패 | 1.0E-3/yr | OREDA |
| T1.10 | 열응력 균열 | 2.5E-3/yr | FI=2.5 |

**FI → λ 변환:**
- FI = 1 → λ = 1E-4/yr (Very Low)
- FI = 2 → λ = 1E-3/yr (Low)
- FI = 3 → λ = 5E-3/yr (Medium)
- FI = 4 → λ = 1E-2/yr (High)
- FI = 5 → λ = 5E-2/yr (Very High)

#### 2.2.2 Prevention Barrier Nodes (Conditional Probability)

| Node | Description | PFD | CPT Logic |
|------|-------------|-----|-----------|
| PB1.1 | Leak Test | 0.1 | P(fail\|demand) = 0.1 |
| PB1.2 | PT + Alarm | 0.01 | P(fail\|demand) = 0.01 |
| PB1.3 | TT + Alarm | 0.01 | P(fail\|demand) = 0.01 |
| PB1.4 | LT + Alarm | 0.01 | P(fail\|demand) = 0.01 |
| PB1.5 | ESD (SSLCS) | 0.01 | P(fail\|demand) = 0.01 |
| PB1.6 | PSV | 0.01 | P(fail\|demand) = 0.01 |
| PB1.7 | CO2 Detector | 0.1 | P(fail\|demand) = 0.1 |
| PB1.8 | 정기 유지보수 | 0.1 | P(fail\|demand) = 0.1 |
| PB1.9 | Valve position | 0.01 | P(fail\|demand) = 0.01 |

#### 2.2.3 Top Event Node

| Node | Description | CPT |
|------|-------------|-----|
| TE1 | CO2 Containment Loss | OR-gate logic |

**CPT for TE1:**
```
P(TE1=True) = 1 - ∏[1 - P(Ti) × P(PBi_fail)]
```

#### 2.2.4 Mitigation Barrier Nodes

| Node | Description | PFD | CPT Logic |
|------|-------------|-----|-----------|
| MB1.1 | ESD (누출 후) | 0.01 | P(fail\|TE1) = 0.01 |
| MB1.2 | Drip Tray | 0.1 | P(fail\|TE1) = 0.1 |
| MB1.3 | PPE | 0.1 | P(fail\|TE1) = 0.1 |
| MB1.4 | Emergency Shower | 0.1 | P(fail\|TE1) = 0.1 |
| MB1.5 | Emergency Vent | 0.1 | P(fail\|TE1) = 0.1 |
| MB1.6 | Emergency Procedure | 0.1 | P(fail\|TE1) = 0.1 |
| MB1.7 | Alarm | 0.01 | P(fail\|TE1) = 0.01 |

#### 2.2.5 Consequence Nodes

| Node | Description | CPT |
|------|-------------|-----|
| C1.1 | 인명피해 (질식) | P(C1.1\|TE1, MB_fail) |
| C1.2 | 인명피해 (저온화상) | P(C1.2\|TE1, MB_fail) |
| C1.3 | 장비 손상 | P(C1.3\|TE1, MB_fail) |
| C1.4 | 인접 구역 오염 | P(C1.4\|TE1, MB_fail) |
| C1.5 | Steam 라인 오염 | P(C1.5\|T1.8, MB_fail) |

---

## 3. TE2-BN: MeOH Containment Loss

### 3.1 Network Structure

(Similar structure to TE1-BN, with MeOH-specific nodes)

### 3.2 Node Definitions

#### 3.2.1 Threat Nodes

| Node | Description | Prior P | Source |
|------|-------------|---------|--------|
| T2.1 | 매니폴드/배관 누출 | 2.5E-3/yr | FI=2.5 |
| T2.2 | 플랜지/개스킷 실패 | 1.0E-3/yr | OREDA |
| T2.3 | Cargo hose 파손 | 2.5E-3/yr | FI=2.5 |
| T2.4 | 펌프 seal 누출 | 1.0E-3/yr | OREDA |
| T2.5 | PSV 작동 | 1.0E-3/yr | FI=2.0 (lower pressure) |
| T2.6 | MeOH Heater 손상 | 5.0E-3/yr | FI=3.0 |
| T2.7 | 탱크 손상 | 2.5E-3/yr | FI=2.5 |
| T2.8 | 밸브 실패 | 1.0E-3/yr | OREDA |
| T2.9 | 파이프라인 부식 | 1.0E-3/yr | FI=2.0 |
| T2.10 | 저온 MeOH 미반영 | 5.0E-2/yr | FI=5.0 (★High) |

#### 3.2.2 Prevention Barrier Nodes

| Node | Description | PFD | CCF Group |
|------|-------------|-----|-----------|
| PB2.1 | Leak Test | 0.1 | Human |
| PB2.2 | PT + Alarm | 0.01 | Instrumentation |
| PB2.3 | TT + Alarm | 0.01 | Instrumentation |
| PB2.4 | LT + Alarm | 0.01 | Instrumentation |
| PB2.5 | ESD | 0.01 | Control System |
| PB2.6 | Flammable Detector | 0.1 | Detection |
| PB2.7 | 정기 유지보수 | 0.1 | Human |
| PB2.8 | MeOH 특수 도장 | 0.01 | Material |
| PB2.9 | Valve position | 0.01 | Instrumentation |

#### 3.2.3 Mitigation Barrier Nodes

| Node | Description | PFD | CCF Group |
|------|-------------|-----|-----------|
| MB2.1 | ESD | 0.01 | Control System |
| MB2.2 | Drip Tray | 0.1 | Containment |
| MB2.3 | PPE | 0.1 | Human |
| MB2.4 | Eye-wash/Shower | 0.1 | Human |
| MB2.5 | Emergency Vent | 0.1 | HVAC |
| MB2.6 | Emergency Procedure | 0.1 | Human |
| MB2.7 | Foam System | 0.1 | Fire |
| MB2.8 | Fire Detection | 0.1 | Fire |
| MB2.9 | Alarm | 0.01 | Detection |

#### 3.2.4 Consequence Nodes

| Node | Description | SI |
|------|-------------|-----|
| C2.1 | 인명피해 (독성) | 4 |
| C2.2 | 화재/폭발 | 4 |
| C2.3 | 장비 손상 | 3 |
| C2.4 | 해양오염 | 2 |
| C2.5 | Steam 라인 오염 | 3 |

---

## 4. TE3-BN: Cross-Contamination (★ Critical)

### 4.1 Network Structure

```
Layer 1: Threats (Root Nodes) - Changeover 모드 전용
┌──────────────────────────────────────────────────────────────────────────┐
│  T3.1     T3.2     T3.3     T3.4     T3.5     T3.6     T3.7     T3.8    │
│ CO2잔류  MeOH잔류  불완전   Sampling  밸브누출  SIMOPs   절차    LFSS    │
│   │        │        │        │        │    ★★★   미준수   경유    │
│   ▼        ▼        ▼        ▼        ▼        ▼        ▼        ▼      │
└──────────────────────────────────────────────────────────────────────────┘
                              │
Layer 2: Prevention Barriers  │
┌──────────────────────────────────────────────────────────────────────────┐
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐       │
│  │ PB3.1   │  │ PB3.2   │  │ PB3.3   │  │ PB3.5   │  │ PB3.8   │       │
│  │CO2 Drain│  │MeOH Prg │  │Sampling │  │ SIMOPs  │  │Interlock│       │
│  └────┬────┘  └────┬────┘  └────┬────┘  └────┬────┘  └────┬────┘       │
│       │            │            │            │            │             │
│       └────────────┴────────────┼────────────┴────────────┘             │
│                                 │                                       │
│  ★ 대부분 절차적 배리어 (Human CCF 취약)                               │
└─────────────────────────────────┼───────────────────────────────────────┘
                                  │
Layer 3: Top Event                │
┌─────────────────────────────────▼───────────────────────────────────────┐
│                            ┌───────┐                                    │
│                            │  TE3  │                                    │
│                            │Cross- │                                    │
│                            │Contam │                                    │
│                            └───┬───┘                                    │
└────────────────────────────────┼────────────────────────────────────────┘
                                 │
Layer 4: Mitigation Barriers     │
┌────────────────────────────────┼────────────────────────────────────────┐
│      ┌─────────────────────────┼─────────────────────┐                  │
│      │         │               │           │         │                  │
│ ┌────▼────┐ ┌──▼───┐ ┌────────▼────┐ ┌────▼───┐ ┌──▼───┐              │
│ │ MB3.1   │ │MB3.2 │ │   MB3.3     │ │ MB3.4  │ │MB3.5 │              │
│ │ 분리    │ │Purge │ │ 품질Alarm   │ │ LFSS   │ │ 절차 │              │
│ │ 처리    │ │      │ │             │ │ 격리   │ │      │              │
│ └────┬────┘ └──┬───┘ └─────┬──────┘ └────┬───┘ └──┬───┘              │
└──────┼─────────┼───────────┼─────────────┼────────┼─────────────────────┘
       │         │           │             │        │
Layer 5: Consequences
┌──────▼─────────▼───────────▼─────────────▼────────▼─────────────────────┐
│ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐            │
│ │  C3.1   │ │  C3.2   │ │  C3.3   │ │  C3.4   │ │  C3.5   │            │
│ │ 품질    │ │드라이   │ │  엔진   │ │ 혼합물  │ │ SIMOPs  │            │
│ │ 저하    │ │아이스   │ │ 트러블  │ │ 반응    │ │ 복합    │            │
│ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘            │
└─────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Node Definitions

#### 4.2.1 Threat Nodes

| Node | Description | Prior P | Source | Mode |
|------|-------------|---------|--------|------|
| T3.1 | 배관 내 CO2 잔류 | 1.0E-2/yr | FI=4.5 | CO2→MeOH |
| T3.2 | 배관 내 MeOH 잔류 | 2.5E-3/yr | FI=2.5 | MeOH→CO2 |
| T3.3 | 불완전 Purging | 5.0E-3/yr | FI=3.0 | Both |
| T3.4 | Sampling 실패 | 1.0E-2/yr | FI=3.5 | Both |
| T3.5 | 밸브 누출 | 1.0E-3/yr | OREDA | Both |
| T3.6 | **SIMOPs 간섭** | **1.0E-2/yr** | FI=4.5 (★★★) | Both |
| T3.7 | 절차 미준수 | 5.0E-3/yr | Human Error | Both |
| T3.8 | LFSS 경유 오염 | 5.0E-3/yr | FI=3.0 | MeOH→CO2 |

#### 4.2.2 Prevention Barrier Nodes

| Node | Description | PFD | CCF Group | Critical? |
|------|-------------|-----|-----------|-----------|
| PB3.1 | CO2 Line Drain | 0.1 | Human | ★ |
| PB3.2 | MeOH Purging | 0.1 | Human | ★ |
| PB3.3 | 품질 Sampling | 0.1 | Human | ★ |
| PB3.4 | 밸브 Lineup | 0.1 | Human | ★ |
| PB3.5 | SIMOPs 절차 | 0.1 | Human | ★★★ |
| PB3.6 | 가스 분석기 | 0.1 | Detection | |
| PB3.7 | 온도/압력 감시 | 0.01 | Instrumentation | |
| PB3.8 | Mode Interlock | 0.01 | Control System | |

**★ Critical Finding:** TE3의 Prevention Barrier 중 6/8 (75%)가 Human CCF 그룹
→ Human Error 시 다중 배리어 동시 실패 가능

#### 4.2.3 Mitigation Barrier Nodes

| Node | Description | PFD | CCF Group |
|------|-------------|-----|-----------|
| MB3.1 | 오염 화물 분리 | 0.1 | Human |
| MB3.2 | 비상 Purging | 0.1 | Human |
| MB3.3 | 품질 이상 알람 | 0.1 | Detection |
| MB3.4 | LFSS 격리 | 0.01 | Control System |
| MB3.5 | 비상대응 절차 | 0.1 | Human |

#### 4.2.4 Consequence Nodes

| Node | Description | SI(H) | SI(E) | SI(A) |
|------|-------------|-------|-------|-------|
| C3.1 | 화물 품질 저하 | 0 | 0 | 3.5 |
| C3.2 | 드라이아이스 → 장비 | 0 | 0 | 3 |
| C3.3 | LFSS → 엔진 트러블 | 2 | 0 | 4 |
| C3.4 | 혼합물 반응 | 2.5 | 2 | 3 |
| C3.5 | SIMOPs 복합사고 | 2 | 0 | 2.5 |

---

## 5. Common Cause Failure (CCF) Modeling

### 5.1 β-factor Method

CCF를 고려한 배리어 실패 확률:
```
P(A ∩ B) = P(A) × P(B) × (1 - β) + P_CCF × β
```

Where:
- P(A), P(B): 개별 배리어 PFD
- β: CCF factor (0.05 ~ 0.2)
- P_CCF: 공통 원인 실패 확률

### 5.2 CCF Groups and β-factors

| CCF Group | β-factor | Affected Nodes | Rationale |
|-----------|----------|----------------|-----------|
| Instrumentation | 0.10 | PB1.2-4, PB2.2-4, PB3.7 | 공통 전원, 동일 제조사 |
| Control System | 0.05 | PB1.5, PB2.5, PB3.8, MB1.1, MB2.1, MB3.4 | PLC 기반 |
| **Human** | **0.20** | PB1.1,8, PB2.1,7, PB3.1-5, MB3.1,2,5 | **★HighestRisk** |
| Detection | 0.10 | PB1.7, PB2.6, PB3.6, MB1.7, MB2.9, MB3.3 | 센서 기술 |
| Mechanical | 0.05 | PB1.6, PSV | 동일 제조사 |
| Containment | 0.10 | MB1.2, MB2.2 | 동일 재질 |
| Fire | 0.10 | MB2.7, MB2.8 | 공통 화재 조건 |

### 5.3 CCF Impact Analysis

**Human CCF 시나리오 (TE3에서 가장 위험):**

```
Normal Case:
  P(TE3) = P(T3.6) × P(PB3.5_fail) × ... = 1E-2 × 0.1 × ... = Low

CCF Case (Human Error):
  P(TE3|Human_CCF) = P(T3.6) × P(PB3.1-5_all_fail)
                   = 1E-2 × (0.1 + 0.2×0.9)^5  ← β=0.2
                   = 1E-2 × 0.28^5
                   = 1.7E-5  ← 여전히 낮음

BUT: TE3의 Consequence가 높음 (엔진 트러블 → 추진력 상실)
```

---

## 6. Conditional Probability Tables (CPT)

### 6.1 CPT for Top Events

#### TE1 (CO2 Loss) - OR Gate

| Threat Active | All PB Pass | TE1 |
|---------------|-------------|-----|
| False | - | False |
| True | True | False |
| True | False | True |

**Quantitative CPT:**
```
P(TE1=T | T1.x=T, PB_state) = P(T1.x) × ∏P(PB_fail) × (1 - CCF_factor)
```

#### TE3 (Cross-Contamination) - OR Gate with Human CCF

| Threat Active | All PB Pass | Human CCF | TE3 |
|---------------|-------------|-----------|-----|
| False | - | - | False |
| True | True | False | False |
| True | True | True | True (β=0.2) |
| True | False | - | True |

### 6.2 CPT for Consequences

#### C1.1 (질식) from TE1

| TE1 | MB1.1 (ESD) | MB1.3 (PPE) | MB1.6 (절차) | P(C1.1) |
|-----|-------------|-------------|--------------|---------|
| F | - | - | - | 0 |
| T | Pass | Pass | Pass | 0.001 |
| T | Pass | Pass | Fail | 0.01 |
| T | Pass | Fail | Pass | 0.01 |
| T | Pass | Fail | Fail | 0.1 |
| T | Fail | Pass | Pass | 0.01 |
| T | Fail | Pass | Fail | 0.1 |
| T | Fail | Fail | Pass | 0.1 |
| T | Fail | Fail | Fail | 0.5 |

#### C3.3 (Engine Trouble) from TE3

| TE3 | MB3.4 (LFSS격리) | MB3.5 (절차) | P(C3.3) |
|-----|-----------------|--------------|---------|
| F | - | - | 0 |
| T | Pass | Pass | 0.01 |
| T | Pass | Fail | 0.1 |
| T | Fail | Pass | 0.1 |
| T | Fail | Fail | 0.8 |

---

## 7. Python Implementation Notes

### 7.1 Library Selection

**pgmpy** (Python Library for Probabilistic Graphical Models)
- BN structure definition
- CPT specification
- Variable Elimination inference
- Sensitivity analysis

### 7.2 Code Structure

```
src/
├── bayesian_network.py      # BN model definition
│   ├── class TE1_BN         # CO2 Loss model
│   ├── class TE2_BN         # MeOH Loss model
│   └── class TE3_BN         # Cross-Contamination model
├── cpt_calculator.py        # CPT generation
├── inference.py             # Probability inference
├── sensitivity.py           # Sensitivity analysis
└── visualization.py         # BN visualization
```

### 7.3 Key Calculations

1. **Prior Risk (without barriers):**
   ```python
   P_TE = sum(P_threat[i] for i in threats)
   ```

2. **Residual Risk (with barriers):**
   ```python
   P_TE_residual = sum(P_threat[i] * prod(PFD[b] for b in barriers[i])
                       for i in threats)
   ```

3. **Risk Reduction Factor:**
   ```python
   RRF = P_TE / P_TE_residual
   ```

4. **Importance Measures:**
   - Birnbaum: ∂P(TE)/∂P(Barrier_fail)
   - Fussell-Vesely: P(TE|Barrier_fail)/P(TE)
   - RAW: P(TE|Barrier_fail=1)/P(TE)
   - RRW: P(TE)/P(TE|Barrier_fail=0)

---

## 8. Summary

### 8.1 Key Findings

1. **TE3 (Cross-Contamination) has highest inherent risk**
   - High threat probability (T3.6 SIMOPs: FI=4.5)
   - Weak barrier coverage (75% Human CCF)
   - Severe consequences (Engine trouble)

2. **CCF vulnerability in Human group**
   - TE3 barriers heavily dependent on procedural controls
   - β=0.2 for Human group → significant common cause risk

3. **Gap in Prevention for specific threats**
   - T1.8 (Vaporizer damage): No prevention barrier
   - T3.6 (SIMOPs): Only procedural barriers

### 8.2 Recommendations for BN Analysis

1. Focus sensitivity analysis on Human CCF group
2. Evaluate mode-specific risk (CO2 vs MeOH vs Changeover)
3. Quantify SIMOPs risk separately
4. Compare scenarios (New vs 5-year vs Maintenance delayed)

---

**Document Version:** 1.0
**Last Updated:** 2026-01-08
**Author:** Claude Code
**Next Step:** Python implementation (`src/bayesian_network.py`)
