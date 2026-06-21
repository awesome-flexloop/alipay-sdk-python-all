#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherRec import VoucherRec
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopRec(AlipayModel):
    address: Optional[str] = None
    brand_name: Optional[str] = None
    busi_area: Optional[str] = None
    city_id: Optional[str] = None
    cuisine: Optional[str] = None
    distance: Optional[str] = None
    ext_info: Optional[str] = None
    has_hui: Optional[str] = None
    head_shop_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    popularity: Optional[str] = None
    popularity_level: Optional[str] = None
    price_average: Optional[str] = None
    root_display_category_info: Optional[str] = None
    shop_detail_url: Optional[str] = None
    shop_id: Optional[str] = None
    shop_logo_url: Optional[str] = None
    shop_name: Optional[str] = None
    shop_recommend_one_tag_compose: Optional[str] = None
    voucher_list: Optional[List[VoucherRec]] = None
