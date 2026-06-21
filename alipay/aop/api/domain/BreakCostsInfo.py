#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BreakCostsInfo(AlipayModel):
    break_costs_expired: Optional[str] = None
    break_costs_seven_days: Optional[str] = None
    damages_rate: Optional[str] = None
    damages_type: Optional[str] = None
    damages_value: Optional[str] = None
    no_break_costs_flag: Optional[str] = None
    no_break_costs_unit: Optional[str] = None
    no_break_costs_value: Optional[str] = None
