#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentSkuInfo import RentSkuInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantSpuQueryResult(AlipayModel):
    category_id: Optional[str] = None
    out_item_id: Optional[str] = None
    out_item_name: Optional[str] = None
    skus: Optional[List[RentSkuInfo]] = None
    status: Optional[str] = None
