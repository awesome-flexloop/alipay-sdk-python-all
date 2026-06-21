#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardCycleInfo(AlipayModel):
    cycle_charge_start_time: Optional[str] = None
    cycle_charge_type: Optional[str] = None
    cycle_range: Optional[str] = None
    cycle_type: Optional[str] = None
    cycle_value: Optional[str] = None
