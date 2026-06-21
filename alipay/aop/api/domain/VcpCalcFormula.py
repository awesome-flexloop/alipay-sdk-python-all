#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RndBenefitRule import RndBenefitRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VcpCalcFormula(AlipayModel):
    base_count: Optional[str] = None
    max_count: Optional[str] = None
    reduction_amount: Optional[str] = None
    reduction_ratio: Optional[str] = None
    rnd_benefit_rules: Optional[List[RndBenefitRule]] = None
    rounding_mode: Optional[str] = None
    specified_amount: Optional[str] = None
