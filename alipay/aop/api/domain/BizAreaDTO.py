#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizAreaDTO(AlipayModel):
    address: Optional[str] = None
    biz_area_code: Optional[str] = None
    biz_area_english_name: Optional[str] = None
    biz_area_name: Optional[str] = None
    biz_area_type: Optional[str] = None
    biz_area_version: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    coords: Optional[str] = None
    country_code: Optional[str] = None
    country_name: Optional[str] = None
    description: Optional[str] = None
    ext_info: Optional[str] = None
    ge_biz_area_code: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    latitude: Optional[str] = None
    logo: Optional[str] = None
    longitude: Optional[str] = None
    operator: Optional[str] = None
    origin_flag: Optional[str] = None
    shop_count: Optional[str] = None
    show_name: Optional[str] = None
    status: Optional[str] = None
