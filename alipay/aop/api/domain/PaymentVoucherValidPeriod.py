#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherValidPeriod(AlipayModel):
    type: Optional[str] = None
    valid_begin_time: Optional[str] = None
    valid_days_after_receive: Optional[str] = None
    valid_end_time: Optional[str] = None
    wait_days_after_receive: Optional[str] = None
