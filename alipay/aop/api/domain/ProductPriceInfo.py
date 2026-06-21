#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductPriceInfo(AlipayModel):
    price_rate: Optional[str] = None
    product_detail_code: Optional[str] = None
