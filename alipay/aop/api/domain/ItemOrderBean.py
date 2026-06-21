#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttributeBean import AttributeBean
from alipay.aop.api.domain.SideItemBean import SideItemBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemOrderBean(AlipayModel):
    amount: Optional[str] = None
    attribute_list: Optional[List[AttributeBean]] = None
    image_url: Optional[str] = None
    item_id: Optional[str] = None
    item_order_id: Optional[str] = None
    name: Optional[str] = None
    order_id: Optional[str] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    side_item_list: Optional[List[SideItemBean]] = None
    sku_id: Optional[str] = None
    snapshot_id: Optional[str] = None
    spec_name: Optional[str] = None
    spec_value: Optional[str] = None
    thumbnail_url: Optional[str] = None
