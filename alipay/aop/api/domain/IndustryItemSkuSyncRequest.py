#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtInfoPair import ExtInfoPair
from alipay.aop.api.domain.ItemPromoInfoSyncRequest import ItemPromoInfoSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryItemSkuSyncRequest(AlipayModel):
    ext_info: Optional[List[ExtInfoPair]] = None
    origin_price: Optional[str] = None
    price: Optional[str] = None
    price_unit: Optional[str] = None
    promo_infos: Optional[List[ItemPromoInfoSyncRequest]] = None
    sell_status: Optional[str] = None
    sku_attrs: Optional[List[ExtInfoPair]] = None
    sku_id: Optional[str] = None
    sku_image: Optional[str] = None
    sku_name: Optional[str] = None
    stock_num: Optional[str] = None
