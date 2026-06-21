#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WithholdingDetail(AlipayModel):
    due_time: Optional[str] = None
    last_payment_period: Optional[str] = None
    period_number: Optional[str] = None
    withholding_amount: Optional[str] = None
