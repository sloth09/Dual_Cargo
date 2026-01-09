# Dual Cargo System Analysis

> **NOTE:** 이 문서는 설계 데이터(PFD, P&ID)를 1회 분석하여 영구 문서화한 것입니다.
> Claude Code는 이 문서를 참조하고, 원본 PDF를 다시 분석하지 않습니다.

---

## 1. System Overview

### 1.1 Project Information
- **Project:** 이종 화물 운송을 위한 저장 및 적하역 기술개발
- **Ship Type:** 10K Dual Cargo Carrier
- **Cargoes:** LCO2 (Liquid CO2) / MeOH (Methanol)
- **Organization:** Gyeongsang National University (GNU)
- **Document Date:** 2025.09~10

### 1.2 System Configuration

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        DUAL CARGO SYSTEM LAYOUT                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   DRY AIR/INERT GAS ──┐                         ┌── Utility Deck Compartment│
│   FROM MeOH STORAGE ──┼──┐                      │   ┌─────────────────┐    │
│   TO MeOH STORAGE ────┼──┤                      │   │  CO2 DECK TANK  │    │
│   Steam In ───────────┼──┤   ┌─────────────┐    │   │  (CO2 Pump x2)  │    │
│                       │  ├───┤ CO2         │    │   └─────────────────┘    │
│                       │  │   │ VAPORIZER/  │    │                          │
│                       │  │   │ HEATER      │    │                          │
│   Steam In ───────────┼──┤   └─────────────┘    │                          │
│                       │  │                      │                          │
│                       │  │   ┌─────────────┐    │                          │
│                       │  ├───┤ MeOH        │    │                          │
│                       │  │   │ HEATER      │    │                          │
│                       │  │   └─────────────┘    │                          │
│                       │  │                      │                          │
│                       │  │   MANIFOLDS (P/S)    │                          │
│                       │  │   ═══════════════    │                          │
│                       │  │                      │                          │
│   ┌───────────────────┼──┴──────────────────────┼───────────────────────┐  │
│   │                   │     MAIN HEADERS        │                       │  │
│   │   ══════════════════════════════════════════════════════════════    │  │
│   │   LIQUID MAIN ────────────────────────────────────────────────      │  │
│   │   SPRAY MAIN ─────────────────────────────────────────────────      │  │
│   │   VAPOR MAIN ─────────────────────────────────────────────────      │  │
│   │   GAS MAIN ───────────────────────────────────────────────────      │  │
│   │   LFSS VENT ──────────────────────────────────────────────────      │  │
│   │   VENT ───────────────────────────────────────────────────────      │  │
│   │                                                                     │  │
│   │   ┌─────────────────────┐       ┌─────────────────────┐            │  │
│   │   │   NO. 2 CARGO TANK  │       │   NO. 1 CARGO TANK  │            │  │
│   │   │                     │       │                     │            │  │
│   │   │   Dual Cargo Pump   │       │   Dual Cargo Pump   │            │  │
│   │   │      NO.1, NO.2     │       │      NO.1, NO.2     │            │  │
│   │   │                     │       │                     │            │  │
│   │   │   FOOT Valve        │       │   FOOT Valve        │            │  │
│   │   └─────────────────────┘       └─────────────────────┘            │  │
│   │                                                                     │  │
│   │                         VENT MAST                                   │  │
│   │                            ⬆                                        │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Equipment List and Specifications

### 2.1 Cargo Tank (IMO Type-C)

| Item | Unit | Value | Remark |
|------|------|-------|--------|
| Type | - | Type C | IMO |
| BOR | %/day | 0.11 | Boil-Off Rate |
| Capacity | m³ | 5,000 | per tank |
| Number of Tank | EA | 2 | |
| Filling Limit | % | 98 | IGC/IBC Code |
| LCO2 Operating Pressure | bar | 15 | |
| LCO2 Operating Temperature | °C | -28 | @15 bar saturated |
| MeOH Operating Pressure | bar | 4 | |
| MeOH Operating Temperature | °C | -20 | |

### 2.2 Deep Well Pump (Cargo Pump)

| Item | Unit | Value | Remark |
|------|------|-------|--------|
| Capacity | m³/h | 408.3 | per tank (x2 pumps) |
| Adiabatic Efficiency | % | 40 | |
| LCO2 Suction/Discharge Pressure | bar | 15 / 18 | |
| MeOH Suction/Discharge Pressure | bar | 4 / 7 | |
| Pump Power (shaft) | kW | 85.06 | |
| Unloading Duration | hr | 12 | per tank |

### 2.3 CO2 Vaporizer/Heater

| Item | Unit | Value | Remark |
|------|------|-------|--------|
| Duty | kW | 99,310.84 | Aspen HYSYS |
| UA | kJ/C-h | 1,917,352.45 | |
| Pressure Drop | bar | 0.5 | |
| LCO2 Inlet/Outlet Temp | °C | -22.13 / 25 | Tube side |
| Steam Inlet/Outlet Temp | °C | 170.5 | @8 bar saturated |
| LCO2 Inlet/Outlet Pressure | bar | 18 / 17.5 | |
| Steam Pressure | bar | 8 | |
| LCO2 Capacity | m³/h | 1,000 | |

### 2.4 MeOH Heater

| Item | Unit | Value | Remark |
|------|------|-------|--------|
| Duty | kW | 4,143 | Aspen HYSYS |
| UA | kJ/C-h | 89,626.36 | |
| Pressure Drop | bar | 0.5 | |
| MeOH Inlet/Outlet Temp | °C | -20 / 25 | Tube side |
| Steam Inlet/Outlet Temp | °C | 170.5 | @8 bar saturated |
| MeOH Capacity | m³/h | 105.36 | |

### 2.5 CO2 Deck Tank

| Item | Unit | Value | Remark |
|------|------|-------|--------|
| Type | - | Type C | |
| Filling Limit | % | 98 | IGC Code |
| Operating Pressure | bar | 15 | |
| Operating Temperature | °C | -28 | @15 bar saturated |
| Function | - | - | Line purging, drain용 LCO2 저장 |

### 2.6 N2 Generator

| Item | Unit | Value | Remark |
|------|------|-------|--------|
| Capacity | m³/h | 1,000 | |
| Outlet Temperature | °C | 25 | |
| Outlet Pressure | bar | 1.25 | |
| Function | - | - | 불활성화, Dry air 공급 |

### 2.7 Pumps Summary

| Pump | Location | Function | Capacity |
|------|----------|----------|----------|
| Dual Cargo Pump NO.1 | Tank 1 | Cargo unloading | 408.3 m³/h |
| Dual Cargo Pump NO.2 | Tank 1 | Cargo unloading (backup) | 408.3 m³/h |
| Dual Cargo Pump NO.1 | Tank 2 | Cargo unloading | 408.3 m³/h |
| Dual Cargo Pump NO.2 | Tank 2 | Cargo unloading (backup) | 408.3 m³/h |
| CO2 Pump NO.1 | Deck Tank | CO2 transfer | T.B.D |
| CO2 Pump NO.2 | Deck Tank | CO2 transfer (backup) | T.B.D |

---

## 3. Piping System

### 3.1 Main Headers

| Line | Code | Function |
|------|------|----------|
| **LIQUID MAIN** | CL-xxx | Liquid cargo transfer |
| **SPRAY MAIN** | CS-xxx | Tank spray/cool-down |
| **VAPOR MAIN** | CG-xxx | Vapor return/BOG |
| **GAS MAIN** | CG-xxx | Gas transfer |
| **LFSS VENT** | - | Liquefied Fuel Supply System vent |
| **EMERGENCY VENT** | - | Emergency venting |

### 3.2 Line Numbering System

```
FL - 001 - 15A - A - G - B - N
│     │     │    │   │   │   └── Insulation (N: No insulation, C: Cold, H: Heat)
│     │     │    │   │   └────── Pipe Schedule (A: SCH5S, B: SCH10S, ...)
│     │     │    │   └────────── Pipe Material (G: ASTM A312-TP316L SMLS)
│     │     │    └────────────── Pipe Standard (A: ANSI, J: JIS, D: DIN)
│     │     └─────────────────── Piping Size (ND, mm)
│     └───────────────────────── Sequential Number (001-99)
└─────────────────────────────── Fluid Letter (CL: Cargo Liquid, CG: Cargo Vapor)
```

### 3.3 Area Codes

| Code | Area |
|------|------|
| 0 | MANIFOLDS |
| 1 | NO. 1 CARGO TANK |
| 2 | NO. 2 CARGO TANK |
| 3 | MAIN HEADER |
| 4 | CO2 VAPORIZER |
| 5 | MeOH HEATER |
| 6 | VENT |
| 7 | DECK TANK |

---

## 4. Instrumentation

### 4.1 Instrument Types (from P&ID Legend)

| Code | Description |
|------|-------------|
| **PT/PI/PIT** | Pressure Transmitter/Indicator |
| **TT/TI/TIT** | Temperature Transmitter/Indicator |
| **LT/LI/LIT** | Level Transmitter/Indicator |
| **FT/FI/FIT** | Flow Transmitter/Indicator |
| **PIA** | Pressure Indicating Alarm |
| **TIA** | Temperature Indicating Alarm |
| **LIA** | Level Indicating Alarm |
| **PSV** | Pressure Safety Valve |
| **ESDV** | Emergency Shutdown Valve |
| **ZIO/ZIC** | Position Indicator Open/Close |
| **ZSO/ZSC** | Position Switch Open/Close |

### 4.2 Tank Instrumentation (per tank)

| Instrument | Quantity | Function |
|------------|----------|----------|
| PT/PI | 2 | Tank pressure monitoring |
| TT/TI (TE) | 3 | Temperature at 75%, 50%, 25%, Bottom |
| LT/LI | 4 | Level monitoring |
| PSV | 2 | Overpressure protection |
| LSHH/LSH | 2 | High/High-High level switch |
| PIA | 2 | Pressure alarm (H/L, HH/LL) |
| LIA | 6 | Level alarm (H/HH/L/LL) |

### 4.3 Valve Position Monitoring

각 제어 밸브에는 다음 계장이 설치됨:
- ZIO (Position Indicator Open)
- ZIC (Position Indicator Close)
- ZSO (Position Switch Open)
- ZSC (Position Switch Close)

---

## 5. Operating Conditions

### 5.1 Design Criteria by Mode

| Operation | Temperature | Pressure | Duration | Mode |
|-----------|-------------|----------|----------|------|
| **LCO2 Loading (Pressurization)** | -28°C | 15 bar | 12 hr | Normal |
| **LCO2 Loading (BOG return)** | -28°C | 15 bar | 12 hr | Normal |
| **LCO2 Unloading** | -33°C | 11 bar | 12 hr | Normal |
| **CO2 Line Drain** | -28°C/-33°C | 15/11 bar | T.B.D | Normal |
| **MeOH Loading** | -20°C | 4 bar | 12 hr | Normal |
| **MeOH Unloading** | -20°C | 4 bar | 12 hr | Normal |
| **MeOH Line Drain/Purging** | -20°C | 3-4 bar | T.B.D | Normal |
| **CO2 Stripping** | -35°C | 11 bar | 3 hr | Pre-Drydock |
| **MeOH Stripping** | -20°C | 3 bar | 3 hr | Pre-Drydock |
| **Deck Tank Stripping** | -28°C | 15 bar | T.B.D | Pre-Drydock |
| **Warming up** | 25°C | 1.013 bar | 24 hr | Pre-Drydock |
| **Aerating** | 25°C | 1.013 bar | 20 hr | Pre-Drydock |
| **Drying (Bottom/Top Filling)** | 25°C | 1.013 bar | 20 hr | Post-Drydock |
| **Inerting** | 25°C | 1.013 bar | 20 hr | Post-Drydock |
| **Inerting (N2 Generator)** | 25°C | 1.013 bar | 20 hr | Post-Drydock |
| **CO2 Cool-down (Vent)** | -20°C | T.B.D | 5 hr | Post-Drydock |
| **CO2 Cool-down (Shore)** | -20°C | T.B.D | 5 hr | Post-Drydock |

### 5.2 Voyage Duration
- **CO2 Laden Voyage:** 213.9 hr (at 15 knot service speed)
- **MeOH Laden Voyage:** 213.9 hr (at 15 knot service speed)

---

## 6. Safety Systems

### 6.1 Emergency Shutdown (ESD)

**ESD Triggers:**
- High-High Level (LSHH)
- High-High Pressure (PSHH)
- Low-Low Level (LSLL)
- Low-Low Pressure (PSLL)
- Gas Detection (high concentration)
- Fire Detection
- Manual ESD Push Button

**ESD Actions:**
- Close ESDV (Emergency Shutdown Valves)
- Stop cargo pumps
- Activate SSLCS (Ship-Shore Link Communication System)

### 6.2 Pressure Safety Valves (PSV)

| Location | Set Pressure | Function |
|----------|--------------|----------|
| Tank 1 | Design + margin | Overpressure protection |
| Tank 2 | Design + margin | Overpressure protection |
| Deck Tank | Design + margin | Overpressure protection |
| Vaporizer/Heater | Design + margin | Equipment protection |

### 6.3 Gas Detection

| Detector Type | Location | Target |
|---------------|----------|--------|
| CO2 Detector | Tank dome, Engine room | CO2 leak |
| Flammable Gas Detector | Tank dome, Manifold | MeOH vapor |
| O2 Analyzer | Enclosed spaces | Oxygen depletion |

---

## 7. HAZID Findings Summary

### 7.1 Node 1: Cargo Handling System (51 items)

**Hazard Categories:**
1. **External Hazards (8 items)**
   - Crane/falling objects
   - Weather (high/low temp, wind, waves)
   - Adjacent fires
   - Mooring line failure
   - Power failure

2. **Internal Hazards (15 items)**
   - LCO2/MeOH leaks from manifold/piping
   - Pipeline icing (dry ice formation)
   - CO2/MeOH ingress to accommodation/engine room
   - Vaporizer/Heater damage
   - Residual cargo in piping (cross-contamination risk)
   - Impurities in cargo
   - Pump cavitation
   - Thermal shock

3. **Environmental Hazards (1 item)**
   - MeOH discharge to sea

4. **Occupational Hazards (7 items)**
   - Gas accumulation (CO2 asphyxiation, MeOH toxicity)
   - SIMOPs interference
   - Confined space entry
   - Heavy lifting
   - Working at height

5. **Social/Security Hazards (1 item)**
   - Impact on adjacent facilities

6. **Other (2 items)**
   - Low-temp MeOH handling
   - IGC/IBC Code gap (dual cargo regulations)

### 7.2 Node 2: Cargo Tank (31 items)

**Hazard Categories:**
1. **External Hazards (9 items)**
   - Falling objects → tank damage
   - Temperature extremes → BOG generation
   - Vent line icing
   - Ship motion/sloshing
   - Adjacent fires
   - Ship collision

2. **Internal Hazards (3 items)**
   - Overfilling (>98%)
   - Thermal shock (dual cargo mode change)
   - Condensation/corrosion in hold space

3. **Occupational/Other**
   - Similar to Node 1

### 7.3 Critical HAZID Findings for Dual Cargo

| Issue | FI | SI | Risk | Concern |
|-------|----|----|------|---------|
| CO2 residue in piping (MeOH fuel context) | 4.5 | - | High | Cross-contamination |
| IGC/IBC Code gap | 4.5 | - | High | Regulatory approval |
| SIMOPs interference | 4.5 | 2 | High | Operational safety |
| Pipeline icing (dry ice) | 3 | - | Medium | Equipment damage |
| Vaporizer/Heater damage | 3 | - | Medium | Steam line contamination |
| Low-temp MeOH handling | 5 | - | High | Safety system gaps |

---

## 8. Key Findings for Risk Assessment

### 8.1 Cross-Contamination Risk Points

1. **Piping Residue:** After CO2 unloading, residual LCO2 in lines → dry ice formation when MeOH loaded
2. **Inadequate Purging:** If N2 purging incomplete, CO2/MeOH mixing occurs
3. **Valve Leakage:** Cross-connected lines with leaking valves
4. **Sampling Failure:** Quality verification failure before loading

### 8.2 Mode-Specific Hazards

**CO2 Mode:**
- Low temperature (-28°C to -35°C)
- Medium pressure (11-15 bar)
- Asphyxiation risk
- Dry ice formation
- Cold burns

**MeOH Mode:**
- Low temperature (-20°C)
- Low pressure (3-4 bar)
- Toxicity (inhalation, skin contact)
- Flammability (invisible flame)
- Marine pollution

**Changeover Mode:**
- Cross-contamination (HIGHEST RISK)
- Thermal shock (temperature difference ~15°C)
- Incomplete purging
- Regulatory gap (IGC vs IBC)

### 8.3 Safety Barrier Inventory

| Barrier | Type | PFD | Application |
|---------|------|-----|-------------|
| ESD/SSLCS | Hardware | 0.01 | All leak scenarios |
| PSV | Hardware | 0.01 | Overpressure |
| Tank Insulation | Hardware | 0.01 | Thermal protection |
| Gas Detector + Alarm | Hardware/Procedural | 0.1 | Leak detection |
| Drip Tray | Hardware | 0.1 | Spill containment |
| PPE | Procedural | 0.1 | Personnel protection |
| Leak Test | Procedural | 0.1 | Pre-operation check |
| Sampling/Purging | Procedural | 0.1 | Cross-contamination prevention |

---

## 9. LFSS (Liquid Fuel Supply System)

### 9.1 LFSS Overview

MeOH를 Main Engine 및 Generator Engine에 연료로 공급하는 시스템.
Dual Cargo 특성상, MeOH Terminal에서 1회 운송시 Storage Tank Bunkering.

### 9.2 Storage Tank

| Item | Unit | Value | Remark |
|------|------|-------|--------|
| Type | - | Atmospheric | |
| Capacity | m³ | 1,458 | 10% margin 포함 |
| Filling Limit | % | 98 | IBC Code |
| MeOH Pressure | bar | 1 | |
| MeOH Temperature | °C | 25 | 상온 저장 |

### 9.3 Service Tank

| Item | Unit | Value | Remark |
|------|------|-------|--------|
| Type | - | Atmospheric | |
| Capacity | m³ | 54.56 | 8시간 공급량 + 10% margin |
| MeOH Pressure | bar | 1.013 | |
| MeOH Temperature | °C | 25 | |

### 9.4 Engine Fuel Requirements

| Engine | Pressure | Temperature | Flow Rate |
|--------|----------|-------------|-----------|
| Main Engine | 10 bar | 30°C | 2,202 kg/h (2.8 m³/h) |
| Generator Engine | 13 bar | 30°C | 471 kg/h (0.6 m³/h) |

### 9.5 LFSS Operating Modes

1. **Storage Tank Filling:** Cargo handling system에서 MeOH 공급
2. **Laden Voyage:** Main/Generator Engine으로 연료 공급
3. **Service Tank Filling:** Storage Tank에서 Service Tank로 MeOH 공급
4. **Emergency Stop:** N2 purging으로 잔여 MeOH를 Service Tank로 반환

### 9.6 Emergency Stop Procedure

Engine trip 시:
1. N2 공급라인을 통해 N2 공급
2. 배관 내 잔여 MeOH를 Service Tank로 반환
3. N2 Blanket gas는 Vent Mast로 배출

---

## 10. Detailed Operating Procedures

### 10.1 Normal Operation Sequence

```
LCO2 Loading (Pressurization) → LCO2 Loading (BOG Return) → CO2 Line Drain
    ↓
CO2 Laden Voyage (213.9 hr @ 15 knot)
    ↓
LCO2 Unloading → CO2 Line Drain (After Unloading)
    ↓
MeOH Loading/Bunkering → MeOH Line Drain/Purging
    ↓
MeOH Laden Voyage (213.9 hr @ 15 knot)
    ↓
MeOH Unloading → MeOH Line Drain/Purging
    ↓
(Repeat or Pre-Drydock)
```

### 10.2 Procedure Details

#### LCO2 Loading with Pressurization
- **조건:** Post-drydock 완료 후 또는 MeOH unloading 후
- **목적:** 탱크를 대기압에서 15 bar까지 가압하면서 LCO2 적재
- **유량:** 408 m³/h per tank
- **시간:** 12시간
- **BOG 처리:** Shore로 반환하지 않고 탱크 내 축압

#### LCO2 Loading with BOG Return to Shore
- **조건:** 탱크 압력 15 bar 이상
- **유량:** 815 m³/h
- **BOG 처리:** Shore로 반환

#### CO2 Line Drain
- **목적:** 배관 내 잔여 LCO2 제거 (열유입에 따른 증발/압력상승 방지)
- **방법:** Deck Tank에서 LCO2 공급 → Vaporizer로 기화 → 배관 치환
- **중요:** CO2는 불활성 기체이므로 별도 purging 불필요

#### MeOH Loading/Bunkering
- **조건:** -20°C, 4 bar
- **유량:** 408 m³/h per tank
- **시간:** 12시간
- **Blanket Gas:** 탱크 내 CO2를 Shore로 반환
- **LFSS:** MeOH Heater를 통해 상온으로 가열 후 Storage Tank 공급

#### MeOH Line Drain/Purging
- **목적:** 배관 내 잔여 MeOH 제거 (폭발/누출 방지)
- **방법:** CO2 gas로 purging (Deck Tank에서 LCO2 → Vaporizer → CO2 gas)
- **중요:** MeOH는 가연성/독성이므로 반드시 불활성 기체로 purging 필수

### 10.3 Pre-Drydock Operation

| Step | Procedure | Duration | End Criteria |
|------|-----------|----------|--------------|
| 1 | CO2 Stripping | 3 hr | 탱크 내 잔여 CO2 제거 |
| 2 | MeOH Stripping | 3 hr | 탱크 내 잔여 MeOH 제거 |
| 3 | Deck Tank Stripping | T.B.D | Deck Tank 비움 |
| 4 | Warming Up | 24 hr | 탱크 온도 25°C |
| 5 | Aeration | 20 hr | CO2를 Dry Air로 치환 |

### 10.4 Post-Drydock Operation

| Step | Procedure | Duration | End Criteria |
|------|-----------|----------|--------------|
| 1 | Drying (Bottom/Top Filling) | 20 hr | Dew Point ≤ -20°C |
| 2 | Inerting | 20 hr | O2 ≤ 1% |
| 3 | CO2 Cooldown | 5 hr | 탱크 온도 -20°C |

#### Drying Procedure
- **유량:** 1,000 m³/h (N2 Generator)
- **Circulation Factor:** 2
- **방법:** 밀도 차이 이용 (Bottom/Top filling 선택)

#### Inerting Procedure
- **목적:** 산소 농도 1% 이하로 낮춤 (폭발 방지)
- **방법 1:** Shore에서 LCO2 공급 → Vaporizer로 기화 → CO2 gas 공급
- **방법 2:** N2 Generator 사용 (Shore LCO2 불가 시)

#### CO2 Cooldown Procedure
- **Cooldown Rate:** 10°C/h (열충격 방지)
- **방법:** LCO2를 Spray로 분사
- **BOG 처리:** Vent 또는 Shore 반환

---

## 11. Safety-Critical Parameters

### 11.1 Temperature Limits

| Parameter | Value | Concern |
|-----------|-------|---------|
| Cooldown Rate | 10°C/h max | 열충격 방지 |
| LCO2 Operating Temp | -28°C | 설계 기준 |
| MeOH Operating Temp | -20°C | 설계 기준 |
| Dew Point (after drying) | ≤ -20°C | Icing 방지 |

### 11.2 Pressure Limits

| Parameter | Value | Concern |
|-----------|-------|---------|
| Cargo Tank Design | >15 bar | Type-C requirement |
| LCO2 Operating | 15 bar | Normal operation |
| MeOH Operating | 4 bar | Normal operation |
| PSV Set | Design + margin | Overpressure protection |

### 11.3 Composition Limits

| Parameter | Value | Concern |
|-----------|-------|---------|
| O2 (after inerting) | ≤ 1% | 폭발 방지 |
| CO2 in accommodation | < 0.5% | 질식 방지 |
| MeOH vapor | < LEL (6%) | 화재/폭발 방지 |

---

## 12. Additional Documents

다음 문서는 필요 시 추가 분석:
- **02. Heat and Material Balance:** 상세 유량, 온도, 압력 데이터 (51 pages)

---

## 13. Document References

| Document | Content | Pages | Status |
|----------|---------|-------|--------|
| 01. Overall PFD & FFD | 전체 PFD, 운전 절차 개요 | 24 | Analyzed |
| 03. 운전제어지침서 | 장비 사양, 상세 운전 절차, LFSS | 52 | **Analyzed** |
| 06. P&ID Cargo Containment | 상세 P&ID, 계장 목록 | 12 | Analyzed |
| HAZID Worksheets | Node 1 (51 items), Node 2 (31 items) | Excel | Analyzed |

---

**Document Version:** 2.0
**Last Updated:** 2026-01-08
**Author:** Claude Code (automated analysis)
**Changes in v2.0:**
- Added detailed equipment specifications from 운전제어지침서
- Added LFSS system information
- Added detailed operating procedures
- Added safety-critical parameters
