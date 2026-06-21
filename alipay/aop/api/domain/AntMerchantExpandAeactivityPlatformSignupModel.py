#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopExtInfo import ShopExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAeactivityPlatformSignupModel(AlipayModel):
    catering_url: Optional[str] = None
    ele_address: Optional[str] = None
    ele_brand_id: Optional[str] = None
    ele_brand_name: Optional[str] = None
    ele_category_1: Optional[str] = None
    ele_category_2: Optional[str] = None
    ele_latitude: Optional[str] = None
    ele_longitude: Optional[str] = None
    ele_outdoor_pic_url: Optional[str] = None
    ele_phone: Optional[str] = None
    ele_shop_name: Optional[str] = None
    ele_shopid: Optional[str] = None
    ext_info: Optional[List[ShopExtInfo]] = None
    sn_code: Optional[str] = None
