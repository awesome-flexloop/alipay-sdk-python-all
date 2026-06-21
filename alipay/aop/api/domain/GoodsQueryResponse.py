#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsQueryResponse(AlipayModel):
    alipay_goods_id: Optional[str] = None
    buying_url: Optional[str] = None
    goods_comment: Optional[str] = None
    goods_description_label: Optional[str] = None
    goods_id: Optional[str] = None
    goods_label: Optional[str] = None
    goods_name: Optional[str] = None
    goods_type: Optional[str] = None
    main_pic_url: Optional[str] = None
    mini_app_id: Optional[str] = None
    order_number: Optional[str] = None
    original_price: Optional[str] = None
    pid: Optional[str] = None
    publish_cities: Optional[str] = None
    remaining_quantity: Optional[str] = None
    sell_price: Optional[str] = None
    sold_quantity: Optional[str] = None
    total_quantity: Optional[str] = None
