#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WidgetGoodsInfo(AlipayModel):
    buying_url: Optional[str] = None
    goods_brand: Optional[str] = None
    goods_comment: Optional[str] = None
    goods_description_label: Optional[str] = None
    goods_id: Optional[str] = None
    goods_label: Optional[str] = None
    goods_name: Optional[str] = None
    goods_type: Optional[str] = None
    main_pic_url: Optional[str] = None
    need_public_promo: Optional[str] = None
    order_number: Optional[str] = None
    original_price: Optional[str] = None
    publish_cities: Optional[str] = None
    remaining_quantity: Optional[str] = None
    sell_price: Optional[str] = None
    sell_tag_list: Optional[str] = None
    sold_quantity: Optional[str] = None
    status: Optional[str] = None
    total_quantity: Optional[str] = None
