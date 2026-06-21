#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZMGOCycleFlexConfig(AlipayModel):
    cycle_flex_withhold_fee_name: Optional[str] = None
    cycle_flex_withhold_max_price: Optional[str] = None
    cycle_flex_withhold_total_period_count: Optional[str] = None
