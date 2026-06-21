#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApeSkuInfo import ApeSkuInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeRetailItem(AlipayModel):
    available_times: Optional[str] = None
    brand: Optional[str] = None
    buy_url: Optional[str] = None
    cate: Optional[str] = None
    description: Optional[str] = None
    goods_id: Optional[str] = None
    id: Optional[str] = None
    ip_role_id: Optional[str] = None
    ip_role_open_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    need_public_promo: Optional[str] = None
    pic_url_list: Optional[str] = None
    promo_pic_url_list: Optional[str] = None
    row_type: Optional[str] = None
    shop_id: Optional[str] = None
    sku_list: Optional[List[ApeSkuInfo]] = None
    status: Optional[str] = None
    store_id: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
