#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteligentItemInfo(AlipayModel):
    item_ids: Optional[str] = None
    item_imgs: Optional[str] = None
    item_link: Optional[str] = None
    item_name: Optional[str] = None
    item_text: Optional[str] = None
    max_discount_num: Optional[str] = None
    min_consume_num: Optional[str] = None
    original_price: Optional[str] = None
    sku_min_consume: Optional[str] = None
    total_max_discount_num: Optional[str] = None
