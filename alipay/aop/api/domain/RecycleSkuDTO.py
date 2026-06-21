#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSkuAttrDTO import RecycleSkuAttrDTO
from alipay.aop.api.domain.RecycleSkuPriceDTO import RecycleSkuPriceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleSkuDTO(AlipayModel):
    expired_time: Optional[str] = None
    sku_attrs: Optional[List[RecycleSkuAttrDTO]] = None
    sku_price: Optional[RecycleSkuPriceDTO] = None
    status: Optional[str] = None
