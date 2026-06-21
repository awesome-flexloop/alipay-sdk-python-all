#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarFuellingShopModifyModel(AlipayModel):
    address: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    lat: Optional[str] = None
    lon: Optional[str] = None
    out_shop_id: Optional[str] = None
    pay_url: Optional[str] = None
    poi_id: Optional[str] = None
    province_code: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_status: Optional[str] = None
