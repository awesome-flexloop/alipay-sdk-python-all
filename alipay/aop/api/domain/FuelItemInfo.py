#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FuelItemSkuCreateInfo import FuelItemSkuCreateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FuelItemInfo(AlipayModel):
    creator_id: Optional[str] = None
    creator_type: Optional[str] = None
    ext_info: Optional[str] = None
    front_category_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    name: Optional[str] = None
    sku_list: Optional[List[FuelItemSkuCreateInfo]] = None
    sort: Optional[str] = None
    status: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
    type: Optional[str] = None
