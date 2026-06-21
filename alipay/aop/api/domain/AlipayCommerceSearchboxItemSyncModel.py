#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSearchboxItemSyncModel(AlipayModel):
    category_id: Optional[str] = None
    item_desc: Optional[str] = None
    item_id: Optional[str] = None
    item_image: Optional[str] = None
    item_name: Optional[str] = None
    item_order: Optional[str] = None
    item_title: Optional[str] = None
    item_url: Optional[str] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    price_unit: Optional[str] = None
