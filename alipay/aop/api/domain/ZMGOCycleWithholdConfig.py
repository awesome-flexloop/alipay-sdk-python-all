#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZMGOCycleWithholdConfig(AlipayModel):
    deduct_plan: Optional[str] = None
    exemption_period: Optional[str] = None
    period: Optional[str] = None
    period_type: Optional[str] = None
    support_cycle_withhold_high_mode: Optional[str] = None
    support_exemption_period: Optional[str] = None
    withhold_mode: Optional[str] = None
