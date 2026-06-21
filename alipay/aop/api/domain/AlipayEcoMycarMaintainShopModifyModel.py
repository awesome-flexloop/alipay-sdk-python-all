#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMaintainShopModifyModel(AlipayModel):
    address: Optional[str] = None
    alipay_account: Optional[str] = None
    brand_ids: Optional[str] = None
    city_code: Optional[str] = None
    close_time: Optional[str] = None
    contact_email: Optional[str] = None
    contact_mobile_phone: Optional[str] = None
    contact_name: Optional[str] = None
    district_code: Optional[str] = None
    ext_param: Optional[str] = None
    industry_app_category_id: Optional[str] = None
    industry_category_id: Optional[str] = None
    lat: Optional[str] = None
    lon: Optional[str] = None
    main_image: Optional[str] = None
    merchant_branch_id: Optional[str] = None
    open_time: Optional[str] = None
    other_images: Optional[str] = None
    out_shop_id: Optional[str] = None
    province_code: Optional[str] = None
    shop_branch_name: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_tel: Optional[str] = None
    shop_type: Optional[str] = None
    status: Optional[str] = None
