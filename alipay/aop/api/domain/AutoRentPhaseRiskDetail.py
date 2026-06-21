#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AutoRentSingleRiskDetail import AutoRentSingleRiskDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AutoRentPhaseRiskDetail(AlipayModel):
    auto_rent_single_risk_details: Optional[List[AutoRentSingleRiskDetail]] = None
    phase: Optional[str] = None
    risk_level: Optional[str] = None
