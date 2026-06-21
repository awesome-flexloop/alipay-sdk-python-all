#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsDetail(AlipayModel):
    alipay_goods_id: Optional[str] = None
    body: Optional[str] = None
    categories_tree: Optional[str] = None
    goods_category: Optional[str] = None
    goods_ean_id: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    show_url: Optional[str] = None
