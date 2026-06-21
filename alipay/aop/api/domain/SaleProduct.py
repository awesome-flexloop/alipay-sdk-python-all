#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ProductProvider import ProductProvider
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaleProduct(AlipayModel):
    channel_type: Optional[str] = None
    id: Optional[str] = None
    market_price: Optional[str] = None
    product_provider: Optional[ProductProvider] = None
    sale_price: Optional[str] = None
    status: Optional[str] = None
