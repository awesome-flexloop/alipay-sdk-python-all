#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MutipleCurrencyDetail(AlipayModel):
    ext_info: Optional[str] = None
    payment_amount: Optional[str] = None
    payment_currency: Optional[str] = None
    settlement_amount: Optional[str] = None
    settlement_currency: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_currency: Optional[str] = None
