#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityExchangeVoucher(AlipayModel):
    amount: Optional[str] = None
    floor_amount: Optional[str] = None
    overdue_refundable: Optional[str] = None
    refundable: Optional[str] = None
    sale_amount: Optional[str] = None
