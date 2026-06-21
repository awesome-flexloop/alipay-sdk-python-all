#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttributeBean import AttributeBean
from alipay.aop.api.domain.DiscountSkuBean import DiscountSkuBean
from alipay.aop.api.domain.OriginSkuBean import OriginSkuBean
from alipay.aop.api.domain.SideItemBean import SideItemBean
from alipay.aop.api.domain.SkuBean import SkuBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemBean(AlipayModel):
    attribute_list: Optional[List[AttributeBean]] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    item_discount_sku: Optional[DiscountSkuBean] = None
    item_id: Optional[str] = None
    item_sort: Optional[str] = None
    menu_id: Optional[str] = None
    name: Optional[str] = None
    origin_sku: Optional[OriginSkuBean] = None
    quantity: Optional[str] = None
    required: Optional[str] = None
    show_type: Optional[str] = None
    side_item_list: Optional[List[SideItemBean]] = None
    sku_list: Optional[List[SkuBean]] = None
    spec_name: Optional[str] = None
    thumbnail_url: Optional[str] = None
