#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StoreExtendInfo(AlipayModel):
    address: Optional[str] = None
    address_ext_info: Optional[str] = None
    city_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    province_name: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    telephone: Optional[str] = None
    trade_id: Optional[str] = None
