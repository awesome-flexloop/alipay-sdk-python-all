#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RechargeConfigTuitionDTO(AlipayModel):
    ext_info: Optional[str] = None
    first_payment_time: Optional[str] = None
    interval: Optional[str] = None
    last_payment_time: Optional[str] = None
    period_type: Optional[str] = None
    periods: Optional[str] = None
    total_amount: Optional[str] = None
