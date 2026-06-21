#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WarehouseVO(AlipayModel):
    address: Optional[str] = None
    area_code: Optional[str] = None
    area_name: Optional[str] = None
    biz_status: Optional[str] = None
    cainiao_code: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    contact: Optional[str] = None
    lat: Optional[str] = None
    lon: Optional[str] = None
    owner_id: Optional[str] = None
    phone: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    shop_id: Optional[str] = None
    warehouse_code: Optional[str] = None
    warehouse_name: Optional[str] = None
    warehouse_type: Optional[str] = None
