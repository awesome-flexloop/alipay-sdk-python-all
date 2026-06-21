#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcpromoGoodsList(AlipayModel):
    available_city_list: Optional[str] = None
    brand: Optional[str] = None
    buy_url: Optional[str] = None
    cate: Optional[str] = None
    cate_cnt: Optional[str] = None
    comment_cnt: Optional[str] = None
    content: Optional[str] = None
    current_price: Optional[str] = None
    deposit_amount: Optional[str] = None
    detail_pic_num: Optional[str] = None
    free_shipping: Optional[str] = None
    fresh_degree: Optional[str] = None
    host_app_id: Optional[str] = None
    id: Optional[str] = None
    material_list: Optional[str] = None
    order_url: Optional[str] = None
    origin_price: Optional[str] = None
    pic_url_list: Optional[str] = None
    price_unit: Optional[str] = None
    promo_pic_url_list: Optional[str] = None
    pub_time: Optional[str] = None
    rating: Optional[str] = None
    rental_date: Optional[str] = None
    rental_free: Optional[str] = None
    sale_number: Optional[str] = None
    self_pickup: Optional[str] = None
    share_cnt: Optional[str] = None
    shipment_rate: Optional[str] = None
    shipments: Optional[str] = None
    shipping_money: Optional[str] = None
    shop_name: Optional[str] = None
    source_id: Optional[str] = None
    spu_id: Optional[str] = None
    status: Optional[str] = None
    stock_num: Optional[str] = None
    store_rating: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
