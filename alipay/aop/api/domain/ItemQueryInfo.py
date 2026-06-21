#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemQueryInfo(AlipayModel):
    brand: Optional[str] = None
    buy_url: Optional[str] = None
    currency_type: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    lanch_time: Optional[str] = None
    monetary_unit: Optional[str] = None
    price: Optional[str] = None
    promo_pic_url_list: Optional[str] = None
    score: Optional[str] = None
    tags: Optional[str] = None
