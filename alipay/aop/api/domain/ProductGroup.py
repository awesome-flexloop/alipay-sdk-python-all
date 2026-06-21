#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ProductInfo import ProductInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductGroup(AlipayModel):
    count: Optional[str] = None
    product: Optional[ProductInfo] = None
    total_price: Optional[str] = None
