#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LeaseIndustryBean import LeaseIndustryBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodItem(AlipayModel):
    available_city_list: Optional[str] = None
    brand: Optional[str] = None
    cate: Optional[str] = None
    cate_cnt: Optional[str] = None
    comment_cnt: Optional[str] = None
    content: Optional[str] = None
    current_price: Optional[str] = None
    deposit_amount: Optional[str] = None
    detail_pic_num: Optional[str] = None
    detail_url: Optional[str] = None
    discount_rate: Optional[str] = None
    free_shipping_val: Optional[str] = None
    fresh_degree: Optional[str] = None
    front_end_category: Optional[str] = None
    id: Optional[str] = None
    industry_type: Optional[str] = None
    lease_industry_info: Optional[LeaseIndustryBean] = None
    mini_app_id: Optional[str] = None
    operate_time: Optional[str] = None
    origin_price: Optional[str] = None
    pic_url_list: Optional[str] = None
    praise_cnt: Optional[str] = None
    promo_pic_url_list: Optional[str] = None
    pub_time: Optional[str] = None
    rating: Optional[str] = None
    rental_date: Optional[str] = None
    rental_free: Optional[str] = None
    row_type: Optional[str] = None
    self_pickup: Optional[str] = None
    share_cnt: Optional[str] = None
    shipment_rate: Optional[str] = None
    shipments: Optional[str] = None
    shipping_price: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    spu_id: Optional[str] = None
    status: Optional[str] = None
    stock_num: Optional[str] = None
    store_rating: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
