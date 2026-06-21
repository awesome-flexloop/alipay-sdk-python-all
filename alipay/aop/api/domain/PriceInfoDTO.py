#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PriceInfoDTO(AlipayModel):
    additional_price: Optional[str] = None
    discounted_price: Optional[str] = None
    freight: Optional[str] = None
    max_order_price: Optional[str] = None
    merchant_value_price: Optional[str] = None
    min_order_price: Optional[str] = None
    order_price: Optional[str] = None
    price_mode: Optional[str] = None
