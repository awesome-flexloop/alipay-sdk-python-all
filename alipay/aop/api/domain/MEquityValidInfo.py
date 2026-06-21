#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MEquityValidInfo(AlipayModel):
    delay_minutes: Optional[str] = None
    effect_type: Optional[str] = None
    end_date: Optional[str] = None
    relative_minutes: Optional[str] = None
    start_date: Optional[str] = None
    valid_type: Optional[str] = None
