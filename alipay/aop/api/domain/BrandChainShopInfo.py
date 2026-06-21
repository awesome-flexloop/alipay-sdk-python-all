#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InteOpShopBusinessTime import InteOpShopBusinessTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandChainShopInfo(AlipayModel):
    business_time: Optional[List[InteOpShopBusinessTime]] = None
    city_code: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_phone: Optional[str] = None
    detail_address: Optional[str] = None
    district_code: Optional[str] = None
    out_door_images: Optional[str] = None
    province_code: Optional[str] = None
    shop_brand_id: Optional[str] = None
    shop_name: Optional[str] = None
    store_id: Optional[str] = None
