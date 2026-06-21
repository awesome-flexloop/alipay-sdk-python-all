#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardCycle(AlipayModel):
    charge_now: Optional[str] = None
    cycle_charge_type: Optional[str] = None
    cycle_range: Optional[str] = None
    cycle_type: Optional[str] = None
    cycle_value: Optional[str] = None
    period_item_type: Optional[str] = None
    user_select_range_start: Optional[str] = None
