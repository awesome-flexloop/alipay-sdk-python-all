#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserAddressInfoObj(AlipayModel):
    address: Optional[str] = None
    address_order: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    floor_height: Optional[str] = None
    floor_type: Optional[str] = None
    house_number: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    poi_name: Optional[str] = None
    province: Optional[str] = None
