#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherValidPeriodModify(AlipayModel):
    valid_days_after_receive: Optional[str] = None
    valid_end_time: Optional[str] = None
