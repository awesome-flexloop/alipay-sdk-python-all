#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpBlueseaactivityCreateModel(AlipayModel):
    address: Optional[str] = None
    biz_scene: Optional[str] = None
    business_lic: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    food_business_lic: Optional[str] = None
    food_circulate_lic: Optional[str] = None
    food_health_lic: Optional[str] = None
    food_production_lic: Optional[str] = None
    food_service_lic: Optional[str] = None
    indoor_pic: Optional[str] = None
    merchant_logon: Optional[str] = None
    province_code: Optional[str] = None
    shop_entrance_pic: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    tobacco_lic: Optional[str] = None
