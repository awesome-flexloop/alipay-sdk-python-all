#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSkuDTO import RecycleSkuDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleMarketspupriceSyncModel(AlipayModel):
    price_type: Optional[str] = None
    product_code: Optional[str] = None
    skus: Optional[List[RecycleSkuDTO]] = None
