#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopCategoryInfo import ShopCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopSummaryInfo(AlipayModel):
    address: Optional[str] = None
    branch_shop_name: Optional[str] = None
    brand_name: Optional[str] = None
    business_time: Optional[str] = None
    category_infos: Optional[List[ShopCategoryInfo]] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    display_status: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    landline_no: Optional[str] = None
    latitude: Optional[str] = None
    logo: Optional[str] = None
    logo_url: Optional[str] = None
    longitude: Optional[str] = None
    main_image: Optional[str] = None
    main_image_url: Optional[str] = None
    main_shop_name: Optional[str] = None
    mobile_no: Optional[str] = None
    per_pay: Optional[str] = None
    principal_id: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
