#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AddressInfoObj(AlipayModel):
    address: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    full_name: Optional[str] = None
    house_number: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    phone: Optional[str] = None
    poi_name: Optional[str] = None
    province: Optional[str] = None
