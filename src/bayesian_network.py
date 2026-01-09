"""
Bayesian Network Model for Dual Cargo Risk Assessment
======================================================

This module implements Bayesian Network models for:
- TE1: CO2 Containment Loss
- TE2: MeOH Containment Loss
- TE3: Cross-Contamination (Critical)

Author: Claude Code
Date: 2026-01-08
"""

import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import json


class OperatingMode(Enum):
    """Operating modes for Dual Cargo system"""
    CO2 = "CO2"
    MEOH = "MeOH"
    CHANGEOVER = "Changeover"


class CCFGroup(Enum):
    """Common Cause Failure groups"""
    INSTRUMENTATION = "Instrumentation"
    CONTROL_SYSTEM = "Control System"
    HUMAN = "Human"
    DETECTION = "Detection"
    MECHANICAL = "Mechanical"
    CONTAINMENT = "Containment"
    FIRE = "Fire"
    HVAC = "HVAC"
    MATERIAL = "Material"


# CCF Beta factors
CCF_BETA = {
    CCFGroup.INSTRUMENTATION: 0.10,
    CCFGroup.CONTROL_SYSTEM: 0.05,
    CCFGroup.HUMAN: 0.20,
    CCFGroup.DETECTION: 0.10,
    CCFGroup.MECHANICAL: 0.05,
    CCFGroup.CONTAINMENT: 0.10,
    CCFGroup.FIRE: 0.10,
    CCFGroup.HVAC: 0.10,
    CCFGroup.MATERIAL: 0.05,
}


@dataclass
class Threat:
    """Threat node definition"""
    id: str
    description: str
    prior_prob: float  # Annual probability
    mode: OperatingMode
    fi: float  # Frequency Index from HAZID


@dataclass
class Barrier:
    """Barrier node definition"""
    id: str
    description: str
    pfd: float  # Probability of Failure on Demand
    barrier_type: str  # "Prevention" or "Mitigation"
    ccf_group: CCFGroup
    is_hardware: bool


@dataclass
class Consequence:
    """Consequence node definition"""
    id: str
    description: str
    si_h: float  # Severity Index - Human
    si_e: float  # Severity Index - Environmental
    si_a: float  # Severity Index - Asset


def fi_to_probability(fi: float) -> float:
    """
    Convert Frequency Index (FI) to annual probability

    FI = 1 -> 1E-4/yr (Very Low)
    FI = 2 -> 1E-3/yr (Low)
    FI = 3 -> 5E-3/yr (Medium)
    FI = 4 -> 1E-2/yr (High)
    FI = 5 -> 5E-2/yr (Very High)
    """
    if fi <= 1:
        return 1e-4
    elif fi <= 2:
        return 1e-3
    elif fi <= 3:
        return 5e-3
    elif fi <= 4:
        return 1e-2
    else:
        return 5e-2


class BayesianNetwork:
    """Base class for Bayesian Network models"""

    def __init__(self, name: str):
        self.name = name
        self.threats: List[Threat] = []
        self.prevention_barriers: List[Barrier] = []
        self.mitigation_barriers: List[Barrier] = []
        self.consequences: List[Consequence] = []
        self.threat_barrier_map: Dict[str, List[str]] = {}

    def add_threat(self, threat: Threat) -> None:
        self.threats.append(threat)

    def add_prevention_barrier(self, barrier: Barrier) -> None:
        barrier.barrier_type = "Prevention"
        self.prevention_barriers.append(barrier)

    def add_mitigation_barrier(self, barrier: Barrier) -> None:
        barrier.barrier_type = "Mitigation"
        self.mitigation_barriers.append(barrier)

    def add_consequence(self, consequence: Consequence) -> None:
        self.consequences.append(consequence)

    def map_threat_to_barriers(self, threat_id: str, barrier_ids: List[str]) -> None:
        self.threat_barrier_map[threat_id] = barrier_ids

    def calculate_top_event_probability(self,
                                        ccf_active: Optional[CCFGroup] = None,
                                        degraded_barriers: Optional[Dict[str, float]] = None) -> float:
        """
        Calculate probability of Top Event using OR-gate logic

        P(TE) = 1 - ∏[1 - P(Ti) × ∏P(PBj_fail)]

        Args:
            ccf_active: If specified, apply CCF to all barriers in this group
            degraded_barriers: Dict of barrier_id -> new_pfd for scenario analysis
        """
        if degraded_barriers is None:
            degraded_barriers = {}

        # Create barrier lookup with CCF adjustment
        barrier_pfd = {}
        for barrier in self.prevention_barriers:
            pfd = degraded_barriers.get(barrier.id, barrier.pfd)

            # Apply CCF if active
            if ccf_active and barrier.ccf_group == ccf_active:
                beta = CCF_BETA[ccf_active]
                pfd = pfd + beta * (1 - pfd)  # CCF increases failure probability

            barrier_pfd[barrier.id] = pfd

        # Calculate probability for each threat path
        threat_probs = []
        for threat in self.threats:
            # Get barriers for this threat
            barrier_ids = self.threat_barrier_map.get(threat.id, [])

            # Calculate path probability (OR of barriers failing)
            if not barrier_ids:
                # No barriers - threat directly causes TE
                path_prob = threat.prior_prob
            else:
                # All barriers must fail for threat to cause TE
                barrier_fail_prob = 1.0
                for bid in barrier_ids:
                    if bid in barrier_pfd:
                        barrier_fail_prob *= barrier_pfd[bid]
                path_prob = threat.prior_prob * barrier_fail_prob

            threat_probs.append(path_prob)

        # OR-gate: P(TE) = 1 - ∏(1 - P_i)
        prob_no_te = 1.0
        for p in threat_probs:
            prob_no_te *= (1 - p)

        return 1 - prob_no_te

    def calculate_consequence_probability(self,
                                          te_prob: float,
                                          consequence_id: str,
                                          ccf_active: Optional[CCFGroup] = None,
                                          degraded_barriers: Optional[Dict[str, float]] = None) -> float:
        """
        Calculate probability of consequence given Top Event

        P(C) = P(TE) × ∏P(MBj_fail)
        """
        if degraded_barriers is None:
            degraded_barriers = {}

        # Calculate mitigation failure probability
        mb_fail_prob = 1.0
        for barrier in self.mitigation_barriers:
            pfd = degraded_barriers.get(barrier.id, barrier.pfd)

            if ccf_active and barrier.ccf_group == ccf_active:
                beta = CCF_BETA[ccf_active]
                pfd = pfd + beta * (1 - pfd)

            mb_fail_prob *= pfd

        return te_prob * mb_fail_prob

    def sensitivity_analysis(self, parameter: str, range_factor: float = 10) -> Dict[str, float]:
        """
        Perform sensitivity analysis on a single parameter

        Returns dict with baseline, low, high TE probabilities
        """
        baseline = self.calculate_top_event_probability()

        # Find the barrier
        barrier = None
        for b in self.prevention_barriers + self.mitigation_barriers:
            if b.id == parameter:
                barrier = b
                break

        if not barrier:
            # Try threats
            for t in self.threats:
                if t.id == parameter:
                    original = t.prior_prob
                    t.prior_prob = original / range_factor
                    low = self.calculate_top_event_probability()
                    t.prior_prob = original * range_factor
                    high = self.calculate_top_event_probability()
                    t.prior_prob = original
                    return {"baseline": baseline, "low": low, "high": high}
            return {"baseline": baseline, "low": baseline, "high": baseline}

        original_pfd = barrier.pfd

        # Low case (better performance)
        barrier.pfd = original_pfd / range_factor
        low = self.calculate_top_event_probability()

        # High case (worse performance)
        barrier.pfd = min(1.0, original_pfd * range_factor)
        high = self.calculate_top_event_probability()

        # Restore
        barrier.pfd = original_pfd

        return {"baseline": baseline, "low": low, "high": high}

    def importance_measures(self) -> Dict[str, Dict[str, float]]:
        """
        Calculate importance measures for all barriers

        - Birnbaum: ∂P(TE)/∂P(PFD)
        - RAW: Risk Achievement Worth = P(TE|PFD=1)/P(TE)
        - RRW: Risk Reduction Worth = P(TE)/P(TE|PFD=0)
        """
        baseline = self.calculate_top_event_probability()
        results = {}

        for barrier in self.prevention_barriers:
            original_pfd = barrier.pfd

            # RAW: What if barrier always fails?
            barrier.pfd = 1.0
            raw_te = self.calculate_top_event_probability()
            raw = raw_te / baseline if baseline > 0 else float('inf')

            # RRW: What if barrier never fails?
            barrier.pfd = 0.0
            rrw_te = self.calculate_top_event_probability()
            rrw = baseline / rrw_te if rrw_te > 0 else float('inf')

            # Birnbaum (approximate)
            barrier.pfd = original_pfd
            delta = 0.01
            barrier.pfd = original_pfd + delta
            te_plus = self.calculate_top_event_probability()
            barrier.pfd = original_pfd - delta
            te_minus = self.calculate_top_event_probability()
            birnbaum = (te_plus - te_minus) / (2 * delta)

            barrier.pfd = original_pfd

            results[barrier.id] = {
                "description": barrier.description,
                "pfd": original_pfd,
                "birnbaum": birnbaum,
                "raw": raw,
                "rrw": rrw
            }

        return results


class TE1_BayesianNetwork(BayesianNetwork):
    """Bayesian Network for TE1: CO2 Containment Loss"""

    def __init__(self):
        super().__init__("TE1: CO2 Containment Loss")
        self._initialize_model()

    def _initialize_model(self):
        # Threats
        threats_data = [
            ("T1.1", "매니폴드/배관 누출", 2.5, OperatingMode.CO2),
            ("T1.2", "플랜지/개스킷 실패", 2.0, OperatingMode.CO2),
            ("T1.3", "Cargo hose 파손", 2.5, OperatingMode.CO2),
            ("T1.4", "펌프 seal 누출", 2.0, OperatingMode.CO2),
            ("T1.5", "PSV 작동 (과압)", 3.0, OperatingMode.CO2),
            ("T1.6", "Vent line 결빙", 3.0, OperatingMode.CO2),
            ("T1.7", "탱크 손상 (외부)", 2.5, OperatingMode.CO2),
            ("T1.8", "Vaporizer 손상", 3.0, OperatingMode.CO2),
            ("T1.9", "밸브 개방 실패", 2.0, OperatingMode.CO2),
            ("T1.10", "열응력 균열", 2.5, OperatingMode.CO2),
        ]

        for tid, desc, fi, mode in threats_data:
            self.add_threat(Threat(tid, desc, fi_to_probability(fi), mode, fi))

        # Prevention Barriers
        prevention_data = [
            ("PB1.1", "Leak Test", 0.1, CCFGroup.HUMAN, False),
            ("PB1.2", "PT + Alarm", 0.01, CCFGroup.INSTRUMENTATION, True),
            ("PB1.3", "TT + Alarm", 0.01, CCFGroup.INSTRUMENTATION, True),
            ("PB1.4", "LT + Alarm", 0.01, CCFGroup.INSTRUMENTATION, True),
            ("PB1.5", "ESD (SSLCS)", 0.01, CCFGroup.CONTROL_SYSTEM, True),
            ("PB1.6", "PSV", 0.01, CCFGroup.MECHANICAL, True),
            ("PB1.7", "CO2 Detector", 0.1, CCFGroup.DETECTION, True),
            ("PB1.8", "정기 유지보수", 0.1, CCFGroup.HUMAN, False),
            ("PB1.9", "Valve Position Monitor", 0.01, CCFGroup.INSTRUMENTATION, True),
        ]

        for bid, desc, pfd, ccf, hw in prevention_data:
            self.add_prevention_barrier(Barrier(bid, desc, pfd, "Prevention", ccf, hw))

        # Mitigation Barriers
        mitigation_data = [
            ("MB1.1", "ESD (누출 후)", 0.01, CCFGroup.CONTROL_SYSTEM, True),
            ("MB1.2", "Drip Tray", 0.1, CCFGroup.CONTAINMENT, True),
            ("MB1.3", "PPE", 0.1, CCFGroup.HUMAN, False),
            ("MB1.4", "Emergency Shower", 0.1, CCFGroup.HUMAN, True),
            ("MB1.5", "Emergency Vent", 0.1, CCFGroup.HVAC, True),
            ("MB1.6", "Emergency Procedure", 0.1, CCFGroup.HUMAN, False),
            ("MB1.7", "Alarm", 0.01, CCFGroup.DETECTION, True),
        ]

        for bid, desc, pfd, ccf, hw in mitigation_data:
            self.add_mitigation_barrier(Barrier(bid, desc, pfd, "Mitigation", ccf, hw))

        # Consequences
        consequences_data = [
            ("C1.1", "인명피해 (질식)", 3.5, 0, 0),
            ("C1.2", "인명피해 (저온화상)", 2.5, 0, 0),
            ("C1.3", "장비 손상", 0, 0, 3),
            ("C1.4", "인접 구역 오염", 0, 2, 2),
            ("C1.5", "Steam 라인 오염", 0, 0, 3),
        ]

        for cid, desc, si_h, si_e, si_a in consequences_data:
            self.add_consequence(Consequence(cid, desc, si_h, si_e, si_a))

        # Threat-Barrier mapping (general barriers apply to most threats)
        general_barriers = ["PB1.1", "PB1.2", "PB1.5", "PB1.7", "PB1.8"]
        for threat in self.threats:
            if threat.id == "T1.5":  # PSV 작동
                self.map_threat_to_barriers(threat.id, ["PB1.2", "PB1.4", "PB1.5", "PB1.6"])
            elif threat.id == "T1.8":  # Vaporizer 손상 - NO prevention barrier
                self.map_threat_to_barriers(threat.id, [])  # Critical gap!
            else:
                self.map_threat_to_barriers(threat.id, general_barriers)


class TE2_BayesianNetwork(BayesianNetwork):
    """Bayesian Network for TE2: MeOH Containment Loss"""

    def __init__(self):
        super().__init__("TE2: MeOH Containment Loss")
        self._initialize_model()

    def _initialize_model(self):
        # Threats
        threats_data = [
            ("T2.1", "매니폴드/배관 누출", 2.5, OperatingMode.MEOH),
            ("T2.2", "플랜지/개스킷 실패", 2.0, OperatingMode.MEOH),
            ("T2.3", "Cargo hose 파손", 2.5, OperatingMode.MEOH),
            ("T2.4", "펌프 seal 누출", 2.0, OperatingMode.MEOH),
            ("T2.5", "PSV 작동", 2.0, OperatingMode.MEOH),
            ("T2.6", "MeOH Heater 손상", 3.0, OperatingMode.MEOH),
            ("T2.7", "탱크 손상", 2.5, OperatingMode.MEOH),
            ("T2.8", "밸브 실패", 2.0, OperatingMode.MEOH),
            ("T2.9", "파이프라인 부식", 2.0, OperatingMode.MEOH),
            ("T2.10", "저온 MeOH 미반영", 5.0, OperatingMode.MEOH),  # High risk!
        ]

        for tid, desc, fi, mode in threats_data:
            self.add_threat(Threat(tid, desc, fi_to_probability(fi), mode, fi))

        # Prevention Barriers
        prevention_data = [
            ("PB2.1", "Leak Test", 0.1, CCFGroup.HUMAN, False),
            ("PB2.2", "PT + Alarm", 0.01, CCFGroup.INSTRUMENTATION, True),
            ("PB2.3", "TT + Alarm", 0.01, CCFGroup.INSTRUMENTATION, True),
            ("PB2.4", "LT + Alarm", 0.01, CCFGroup.INSTRUMENTATION, True),
            ("PB2.5", "ESD", 0.01, CCFGroup.CONTROL_SYSTEM, True),
            ("PB2.6", "Flammable Detector", 0.1, CCFGroup.DETECTION, True),
            ("PB2.7", "정기 유지보수", 0.1, CCFGroup.HUMAN, False),
            ("PB2.8", "MeOH 특수 도장", 0.01, CCFGroup.MATERIAL, True),
            ("PB2.9", "Valve Position", 0.01, CCFGroup.INSTRUMENTATION, True),
        ]

        for bid, desc, pfd, ccf, hw in prevention_data:
            self.add_prevention_barrier(Barrier(bid, desc, pfd, "Prevention", ccf, hw))

        # Mitigation Barriers
        mitigation_data = [
            ("MB2.1", "ESD", 0.01, CCFGroup.CONTROL_SYSTEM, True),
            ("MB2.2", "Drip Tray", 0.1, CCFGroup.CONTAINMENT, True),
            ("MB2.3", "PPE", 0.1, CCFGroup.HUMAN, False),
            ("MB2.4", "Eye-wash/Shower", 0.1, CCFGroup.HUMAN, True),
            ("MB2.5", "Emergency Vent", 0.1, CCFGroup.HVAC, True),
            ("MB2.6", "Emergency Procedure", 0.1, CCFGroup.HUMAN, False),
            ("MB2.7", "Foam System", 0.1, CCFGroup.FIRE, True),
            ("MB2.8", "Fire Detection", 0.1, CCFGroup.FIRE, True),
            ("MB2.9", "Alarm", 0.01, CCFGroup.DETECTION, True),
        ]

        for bid, desc, pfd, ccf, hw in mitigation_data:
            self.add_mitigation_barrier(Barrier(bid, desc, pfd, "Mitigation", ccf, hw))

        # Consequences
        consequences_data = [
            ("C2.1", "인명피해 (독성)", 4, 0, 0),
            ("C2.2", "화재/폭발", 4, 2.5, 4),
            ("C2.3", "장비 손상", 0, 0, 3),
            ("C2.4", "해양오염", 0, 2, 0),
            ("C2.5", "Steam 라인 오염", 0, 0, 3),
        ]

        for cid, desc, si_h, si_e, si_a in consequences_data:
            self.add_consequence(Consequence(cid, desc, si_h, si_e, si_a))

        # Threat-Barrier mapping
        general_barriers = ["PB2.1", "PB2.2", "PB2.5", "PB2.6", "PB2.7"]
        for threat in self.threats:
            if threat.id == "T2.10":  # 저온 MeOH 미반영 - coating is key
                self.map_threat_to_barriers(threat.id, ["PB2.8"])
            else:
                self.map_threat_to_barriers(threat.id, general_barriers)


class TE3_BayesianNetwork(BayesianNetwork):
    """Bayesian Network for TE3: Cross-Contamination (★ Critical)"""

    def __init__(self):
        super().__init__("TE3: Cross-Contamination")
        self._initialize_model()

    def _initialize_model(self):
        # Threats - Changeover mode specific
        threats_data = [
            ("T3.1", "배관 내 CO2 잔류", 4.5, OperatingMode.CHANGEOVER),
            ("T3.2", "배관 내 MeOH 잔류", 2.5, OperatingMode.CHANGEOVER),
            ("T3.3", "불완전 Purging", 3.0, OperatingMode.CHANGEOVER),
            ("T3.4", "Sampling 실패", 3.5, OperatingMode.CHANGEOVER),
            ("T3.5", "밸브 누출", 2.0, OperatingMode.CHANGEOVER),
            ("T3.6", "SIMOPs 간섭", 4.5, OperatingMode.CHANGEOVER),  # ★ Critical!
            ("T3.7", "절차 미준수", 3.0, OperatingMode.CHANGEOVER),
            ("T3.8", "LFSS 경유 오염", 3.0, OperatingMode.CHANGEOVER),
        ]

        for tid, desc, fi, mode in threats_data:
            self.add_threat(Threat(tid, desc, fi_to_probability(fi), mode, fi))

        # Prevention Barriers - Note: 75% are Human CCF group!
        prevention_data = [
            ("PB3.1", "CO2 Line Drain", 0.1, CCFGroup.HUMAN, False),
            ("PB3.2", "MeOH Purging", 0.1, CCFGroup.HUMAN, False),
            ("PB3.3", "품질 Sampling", 0.1, CCFGroup.HUMAN, False),
            ("PB3.4", "밸브 Lineup", 0.1, CCFGroup.HUMAN, False),
            ("PB3.5", "SIMOPs 절차", 0.1, CCFGroup.HUMAN, False),
            ("PB3.6", "가스 분석기", 0.1, CCFGroup.DETECTION, True),
            ("PB3.7", "온도/압력 감시", 0.01, CCFGroup.INSTRUMENTATION, True),
            ("PB3.8", "Mode Interlock", 0.01, CCFGroup.CONTROL_SYSTEM, True),
        ]

        for bid, desc, pfd, ccf, hw in prevention_data:
            self.add_prevention_barrier(Barrier(bid, desc, pfd, "Prevention", ccf, hw))

        # Mitigation Barriers
        mitigation_data = [
            ("MB3.1", "오염 화물 분리", 0.1, CCFGroup.HUMAN, False),
            ("MB3.2", "비상 Purging", 0.1, CCFGroup.HUMAN, False),
            ("MB3.3", "품질 이상 알람", 0.1, CCFGroup.DETECTION, True),
            ("MB3.4", "LFSS 격리", 0.01, CCFGroup.CONTROL_SYSTEM, True),
            ("MB3.5", "비상대응 절차", 0.1, CCFGroup.HUMAN, False),
        ]

        for bid, desc, pfd, ccf, hw in mitigation_data:
            self.add_mitigation_barrier(Barrier(bid, desc, pfd, "Mitigation", ccf, hw))

        # Consequences
        consequences_data = [
            ("C3.1", "화물 품질 저하", 0, 0, 3.5),
            ("C3.2", "드라이아이스 → 장비", 0, 0, 3),
            ("C3.3", "LFSS → 엔진 트러블", 2, 0, 4),
            ("C3.4", "혼합물 반응", 2.5, 2, 3),
            ("C3.5", "SIMOPs 복합사고", 2, 0, 2.5),
        ]

        for cid, desc, si_h, si_e, si_a in consequences_data:
            self.add_consequence(Consequence(cid, desc, si_h, si_e, si_a))

        # Threat-Barrier mapping - specific to each threat
        self.map_threat_to_barriers("T3.1", ["PB3.1", "PB3.3", "PB3.6"])
        self.map_threat_to_barriers("T3.2", ["PB3.2", "PB3.3", "PB3.6"])
        self.map_threat_to_barriers("T3.3", ["PB3.1", "PB3.2", "PB3.6", "PB3.7"])
        self.map_threat_to_barriers("T3.4", ["PB3.3", "PB3.6"])
        self.map_threat_to_barriers("T3.5", ["PB3.4", "PB3.7", "PB3.8"])
        self.map_threat_to_barriers("T3.6", ["PB3.5"])  # Only SIMOPs procedure!
        self.map_threat_to_barriers("T3.7", ["PB3.1", "PB3.2", "PB3.3", "PB3.4"])
        self.map_threat_to_barriers("T3.8", ["PB3.2", "PB3.6", "PB3.8"])


class ScenarioAnalyzer:
    """Analyzer for comparing scenarios and modes"""

    def __init__(self):
        self.te1 = TE1_BayesianNetwork()
        self.te2 = TE2_BayesianNetwork()
        self.te3 = TE3_BayesianNetwork()

    def baseline_analysis(self) -> Dict[str, float]:
        """Calculate baseline risk for all Top Events"""
        return {
            "TE1": self.te1.calculate_top_event_probability(),
            "TE2": self.te2.calculate_top_event_probability(),
            "TE3": self.te3.calculate_top_event_probability(),
        }

    def scenario_analysis(self) -> Dict[str, Dict[str, float]]:
        """
        Analyze three scenarios:
        1. New vessel (baseline)
        2. After 5 years (degraded barriers)
        3. Maintenance delayed (some barriers unavailable)
        """
        results = {}

        # Scenario 1: New vessel (baseline)
        results["Scenario 1: New Vessel"] = self.baseline_analysis()

        # Scenario 2: After 5 years (2x degradation)
        degraded = {}
        for barrier in self.te1.prevention_barriers + self.te1.mitigation_barriers:
            degraded[barrier.id] = min(1.0, barrier.pfd * 2)
        for barrier in self.te2.prevention_barriers + self.te2.mitigation_barriers:
            degraded[barrier.id] = min(1.0, barrier.pfd * 2)
        for barrier in self.te3.prevention_barriers + self.te3.mitigation_barriers:
            degraded[barrier.id] = min(1.0, barrier.pfd * 2)

        results["Scenario 2: 5 Years"] = {
            "TE1": self.te1.calculate_top_event_probability(degraded_barriers=degraded),
            "TE2": self.te2.calculate_top_event_probability(degraded_barriers=degraded),
            "TE3": self.te3.calculate_top_event_probability(degraded_barriers=degraded),
        }

        # Scenario 3: Maintenance delayed (procedural barriers at PFD=0.5)
        delayed = {}
        for barrier in self.te1.prevention_barriers:
            if not barrier.is_hardware:
                delayed[barrier.id] = 0.5
        for barrier in self.te2.prevention_barriers:
            if not barrier.is_hardware:
                delayed[barrier.id] = 0.5
        for barrier in self.te3.prevention_barriers:
            if not barrier.is_hardware:
                delayed[barrier.id] = 0.5

        results["Scenario 3: Maintenance Delayed"] = {
            "TE1": self.te1.calculate_top_event_probability(degraded_barriers=delayed),
            "TE2": self.te2.calculate_top_event_probability(degraded_barriers=delayed),
            "TE3": self.te3.calculate_top_event_probability(degraded_barriers=delayed),
        }

        return results

    def mode_comparison(self) -> Dict[str, Dict[str, float]]:
        """Compare risks across operating modes"""
        return {
            "Mode A: CO2": {
                "TE1 (primary)": self.te1.calculate_top_event_probability(),
                "TE2": 0,  # Not applicable in CO2 mode
                "TE3": 0,  # Not applicable
            },
            "Mode B: MeOH": {
                "TE1": 0,  # Not applicable
                "TE2 (primary)": self.te2.calculate_top_event_probability(),
                "TE3": 0,  # Not applicable
            },
            "Mode C: Changeover": {
                "TE1": self.te1.calculate_top_event_probability() * 0.1,  # Reduced exposure
                "TE2": self.te2.calculate_top_event_probability() * 0.1,  # Reduced exposure
                "TE3 (primary)": self.te3.calculate_top_event_probability(),
            },
        }

    def ccf_impact_analysis(self) -> Dict[str, Dict[str, float]]:
        """Analyze impact of CCF for each group"""
        results = {}

        for ccf_group in CCFGroup:
            results[ccf_group.value] = {
                "TE1": self.te1.calculate_top_event_probability(ccf_active=ccf_group),
                "TE2": self.te2.calculate_top_event_probability(ccf_active=ccf_group),
                "TE3": self.te3.calculate_top_event_probability(ccf_active=ccf_group),
            }

        return results

    def generate_report(self) -> str:
        """Generate comprehensive analysis report"""
        report = []
        report.append("=" * 70)
        report.append("DUAL CARGO RISK ASSESSMENT - BAYESIAN NETWORK ANALYSIS")
        report.append("=" * 70)
        report.append("")

        # Baseline
        report.append("1. BASELINE RISK ANALYSIS")
        report.append("-" * 40)
        baseline = self.baseline_analysis()
        for te, prob in baseline.items():
            report.append(f"   {te}: {prob:.2e}/year")
        report.append("")

        # Scenario comparison
        report.append("2. SCENARIO COMPARISON")
        report.append("-" * 40)
        scenarios = self.scenario_analysis()
        for scenario, risks in scenarios.items():
            report.append(f"   {scenario}:")
            for te, prob in risks.items():
                report.append(f"      {te}: {prob:.2e}/year")
            report.append("")

        # Mode comparison
        report.append("3. OPERATING MODE COMPARISON")
        report.append("-" * 40)
        modes = self.mode_comparison()
        for mode, risks in modes.items():
            report.append(f"   {mode}:")
            for te, prob in risks.items():
                if prob > 0:
                    report.append(f"      {te}: {prob:.2e}/year")
            report.append("")

        # CCF impact
        report.append("4. CCF IMPACT ANALYSIS")
        report.append("-" * 40)
        ccf_results = self.ccf_impact_analysis()
        report.append("   (Showing TE3 - most affected by Human CCF)")
        for group, risks in ccf_results.items():
            te3_risk = risks["TE3"]
            baseline_te3 = baseline["TE3"]
            ratio = te3_risk / baseline_te3 if baseline_te3 > 0 else 1
            report.append(f"   {group}: TE3 = {te3_risk:.2e} ({ratio:.1f}x baseline)")
        report.append("")

        # Importance measures for TE3
        report.append("5. BARRIER IMPORTANCE (TE3)")
        report.append("-" * 40)
        importance = self.te3.importance_measures()
        sorted_barriers = sorted(importance.items(), key=lambda x: x[1]["raw"], reverse=True)
        report.append("   Barrier ID | Description        | RAW    | RRW")
        report.append("   " + "-" * 55)
        for bid, measures in sorted_barriers[:10]:
            desc = measures["description"][:18]
            raw = measures["raw"]
            rrw = measures["rrw"]
            report.append(f"   {bid:10} | {desc:18} | {raw:6.1f} | {rrw:6.2f}")
        report.append("")

        # Key findings
        report.append("6. KEY FINDINGS")
        report.append("-" * 40)
        report.append("   1. TE3 (Cross-Contamination) has HIGHEST risk")
        report.append(f"      - Baseline: {baseline['TE3']:.2e}/year")
        report.append(f"      - With Human CCF: {ccf_results['Human']['TE3']:.2e}/year")
        report.append("")
        report.append("   2. T3.6 (SIMOPs) is critical threat with weak barrier")
        report.append("      - Only one procedural barrier (PB3.5)")
        report.append("      - High vulnerability to Human CCF")
        report.append("")
        report.append("   3. Maintenance delay has highest impact on TE3")
        maint_te3 = scenarios["Scenario 3: Maintenance Delayed"]["TE3"]
        report.append(f"      - TE3 increases to {maint_te3:.2e}/year")
        report.append("")

        return "\n".join(report)


def main():
    """Main function to run analysis"""
    analyzer = ScenarioAnalyzer()
    report = analyzer.generate_report()
    print(report)

    # Save report
    with open("output/bn_analysis_report.txt", "w", encoding="utf-8") as f:
        f.write(report)
    print("\nReport saved to output/bn_analysis_report.txt")


if __name__ == "__main__":
    main()
