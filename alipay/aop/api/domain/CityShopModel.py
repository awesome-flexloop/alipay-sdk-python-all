#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CityShopModel(AlipayModel):
    city_id: Optional[str] = None
    city_name: Optional[str] = None
    district_id: Optional[str] = None
    district_name: Optional[str] = None
    pos_shop: Optional[str] = None
    province_id: Optional[str] = None
    province_name: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_status: Optional[str] = None
