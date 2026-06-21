#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayDiscountVO(AlipayModel):
    discount_desc: Optional[str] = None
    discount_name: Optional[str] = None
    full_discount_rate: Optional[str] = None
    has_discount: Optional[str] = None
    is_uneven_discount: Optional[str] = None
