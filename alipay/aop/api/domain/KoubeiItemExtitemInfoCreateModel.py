#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BrandLevelInfo import BrandLevelInfo
from alipay.aop.api.domain.CategoryLevelInfo import CategoryLevelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiItemExtitemInfoCreateModel(AlipayModel):
    brand_level_info_list: Optional[List[BrandLevelInfo]] = None
    brief: Optional[str] = None
    category_level_info_list: Optional[List[CategoryLevelInfo]] = None
    count: Optional[str] = None
    country: Optional[str] = None
    currency: Optional[str] = None
    description: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    inner_goods_id: Optional[str] = None
    item_format: Optional[str] = None
    need_modify: Optional[str] = None
    pack: Optional[str] = None
    picture_id_list: Optional[str] = None
    price: Optional[str] = None
    specification: Optional[str] = None
    unit: Optional[str] = None
