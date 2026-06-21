#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttributeBean import AttributeBean
from alipay.aop.api.domain.CartActivityBean import CartActivityBean
from alipay.aop.api.domain.SideItemBean import SideItemBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuBean(AlipayModel):
    activity: Optional[CartActivityBean] = None
    add_time: Optional[str] = None
    amount: Optional[str] = None
    attr_desc: Optional[str] = None
    inventory: Optional[str] = None
    item_attribute_list: Optional[List[AttributeBean]] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    original_price: Optional[str] = None
    payment_price: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    show_amt: Optional[str] = None
    side_item_list: Optional[List[SideItemBean]] = None
    sku_attribute_list: Optional[List[AttributeBean]] = None
    sku_id: Optional[str] = None
    spec_name: Optional[str] = None
    spec_value: Optional[str] = None
    thumbnail_url: Optional[str] = None
    unit_amount: Optional[str] = None
