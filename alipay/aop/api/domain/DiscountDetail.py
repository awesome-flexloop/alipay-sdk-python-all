#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountDetail(AlipayModel):
    discount_amount: Optional[str] = None
    discount_desc: Optional[str] = None
    discount_type: Optional[str] = None
    id: Optional[str] = None
    is_hit: Optional[str] = None
    is_purchased: Optional[str] = None
    name: Optional[str] = None
