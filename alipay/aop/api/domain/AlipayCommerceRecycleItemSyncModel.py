#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleDeliveryConfigDTO import RecycleDeliveryConfigDTO
from alipay.aop.api.domain.RecycleSkuDTO import RecycleSkuDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleItemSyncModel(AlipayModel):
    delivery_configs: Optional[List[RecycleDeliveryConfigDTO]] = None
    out_biz_id: Optional[str] = None
    product_code: Optional[str] = None
    skus: Optional[List[RecycleSkuDTO]] = None
