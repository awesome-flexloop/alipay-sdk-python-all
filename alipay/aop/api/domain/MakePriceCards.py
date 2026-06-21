#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MakePriceCards(AlipayModel):
    base_price_cent: Optional[str] = None
    expect_promo_price: Optional[str] = None
    lower_promo_price: Optional[str] = None
    product_type: Optional[str] = None
    upper_promo_price: Optional[str] = None
