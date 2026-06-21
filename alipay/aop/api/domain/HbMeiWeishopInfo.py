#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HbMeiWeishopInfo(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    logo: Optional[str] = None
    pirce_per_avg_shop: Optional[str] = None
    poi_name: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    shop_gis: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    star_rate_shop: Optional[str] = None
    status: Optional[str] = None
