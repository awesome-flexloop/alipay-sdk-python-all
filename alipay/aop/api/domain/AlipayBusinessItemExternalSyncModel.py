#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemCategoryInfo import ItemCategoryInfo
from alipay.aop.api.domain.PriceInfo import PriceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessItemExternalSyncModel(AlipayModel):
    end_date: Optional[str] = None
    ext_price_info: Optional[List[PriceInfo]] = None
    ext_prop: Optional[str] = None
    external_category_info: Optional[ItemCategoryInfo] = None
    external_item_id: Optional[str] = None
    inventory: Optional[str] = None
    item_type: Optional[str] = None
    original_price: Optional[str] = None
    picture_info: Optional[str] = None
    promotion_type: Optional[str] = None
    request_id: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    subject: Optional[str] = None
