#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargeRateDTO(AlipayModel):
    biz_type: Optional[str] = None
    charge_type: Optional[str] = None
    fix_rate: Optional[str] = None
    max_amount: Optional[str] = None
    min_amount: Optional[str] = None
    rate_type: Optional[str] = None
    ratio: Optional[str] = None
