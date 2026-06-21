#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateInstanceAmountInfo(AlipayModel):
    merchant_discount_amount: Optional[str] = None
    original_price: Optional[str] = None
    other_discount_amount: Optional[str] = None
    pay_amount: Optional[str] = None
    platform_discount_amount: Optional[str] = None
    receipt_amount: Optional[str] = None
    sale_price: Optional[str] = None
