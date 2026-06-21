#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcShopInfo(AlipayModel):
    address: Optional[str] = None
    city_id: Optional[str] = None
    city_name: Optional[str] = None
    district_id: Optional[str] = None
    district_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mcc_code_1: Optional[str] = None
    mcc_code_2: Optional[str] = None
    mcc_name_1: Optional[str] = None
    mcc_name_2: Optional[str] = None
    outdoor_img_url: Optional[str] = None
    poi_id: Optional[str] = None
    province_id: Optional[str] = None
    province_name: Optional[str] = None
    shop_name: Optional[str] = None
