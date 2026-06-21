#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MStepCashRule import MStepCashRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MEquityWorthInfo(AlipayModel):
    calculate_type: Optional[str] = None
    cash_amount: Optional[str] = None
    dynamic_rule_type: Optional[str] = None
    max_discount_amount: Optional[str] = None
    max_discount_count: Optional[str] = None
    multi_step_cash_rules: Optional[List[MStepCashRule]] = None
    rate: Optional[str] = None
    reduce_to_amount: Optional[str] = None
    rounding_type: Optional[str] = None
    type: Optional[str] = None
