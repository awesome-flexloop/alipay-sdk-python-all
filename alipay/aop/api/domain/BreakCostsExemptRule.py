#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BreakCostsExemptRule(AlipayModel):
    break_costs_7_days: Optional[str] = None
    break_costs_expired: Optional[str] = None
    no_break_costs_flag: Optional[str] = None
    no_break_costs_standard_value: Optional[str] = None
