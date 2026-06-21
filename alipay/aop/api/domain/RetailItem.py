#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RetailItem(AlipayModel):
    available_times: Optional[str] = None
    brand: Optional[str] = None
    buy_url: Optional[str] = None
    cate: Optional[str] = None
    cate_cnt: Optional[str] = None
    content: Optional[str] = None
    detail_url: Optional[str] = None
    goods_id: Optional[str] = None
    id: Optional[str] = None
    ip_role_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    pic_url_list: Optional[str] = None
    promo_pic_url_list: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
