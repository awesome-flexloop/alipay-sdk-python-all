#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayTagVO import AlipayTagVO
from alipay.aop.api.domain.ShopExtInfo import ShopExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandDigitalgroupApplyModifyModel(AlipayModel):
    address: Optional[str] = None
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    business_license_no: Optional[str] = None
    business_license_pic: Optional[str] = None
    business_time: Optional[str] = None
    category_final: Optional[str] = None
    category_one: Optional[str] = None
    channel: Optional[str] = None
    city: Optional[str] = None
    contact_phone: Optional[str] = None
    digital_poi_id: Optional[str] = None
    district: Optional[str] = None
    ext_info: Optional[List[ShopExtInfo]] = None
    g_name: Optional[str] = None
    g_shopid: Optional[str] = None
    latitude: Optional[str] = None
    legal_person_card: Optional[str] = None
    legal_person_name: Optional[str] = None
    longitude: Optional[str] = None
    province: Optional[str] = None
    shop_albums: Optional[List[AlipayTagVO]] = None
    shop_business_status: Optional[str] = None
    shop_videos: Optional[str] = None
    status: Optional[str] = None
    store_head_pic: Optional[str] = None
    store_logo: Optional[str] = None
