#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizUnit(AlipayModel):
    amap_id: Optional[str] = None
    biz_address: Optional[str] = None
    biz_city_code: Optional[str] = None
    biz_city_name: Optional[str] = None
    biz_latitude: Optional[str] = None
    biz_longitude: Optional[str] = None
    biz_province_code: Optional[str] = None
    biz_province_name: Optional[str] = None
    biz_region_code: Optional[str] = None
    biz_region_name: Optional[str] = None
    biz_unit_id: Optional[str] = None
    biz_unit_name: Optional[str] = None
