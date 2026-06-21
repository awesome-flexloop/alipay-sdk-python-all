#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeDataItem(AlipayModel):
    available_city_list: Optional[str] = None
    brand: Optional[str] = None
    buy_url: Optional[str] = None
    cate: Optional[str] = None
    cate_cnt: Optional[str] = None
    comment_cnt: Optional[str] = None
    current_price: Optional[str] = None
    detail_pic_num: Optional[str] = None
    discount: Optional[str] = None
    free_shipping: Optional[str] = None
    id: Optional[str] = None
    mini_app_id: Optional[str] = None
    need_public_promo: Optional[str] = None
    origin_price: Optional[str] = None
    pic_url_list: Optional[str] = None
    praise_cnt: Optional[str] = None
    promo_pic_url_list: Optional[str] = None
    pub_time: Optional[str] = None
    rating: Optional[str] = None
    row_type: Optional[str] = None
    sale_number: Optional[str] = None
    share_cnt: Optional[str] = None
    shipping_money: Optional[str] = None
    shop_id: Optional[str] = None
    source_id: Optional[str] = None
    spu_id: Optional[str] = None
    status: Optional[str] = None
    stock_num: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
