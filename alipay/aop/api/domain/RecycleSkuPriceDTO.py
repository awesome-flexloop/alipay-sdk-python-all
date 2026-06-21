#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecyclePriceExtDTO import RecyclePriceExtDTO
from alipay.aop.api.domain.RecycleSkuPriceExtDTO import RecycleSkuPriceExtDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleSkuPriceDTO(AlipayModel):
    max_price: Optional[str] = None
    min_price: Optional[str] = None
    price_ext: Optional[List[RecyclePriceExtDTO]] = None
    price_extend: Optional[RecycleSkuPriceExtDTO] = None
    sale_price: Optional[str] = None
    sku_price_type: Optional[str] = None
