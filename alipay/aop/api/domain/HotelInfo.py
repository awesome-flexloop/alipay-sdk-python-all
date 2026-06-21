#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HotelInfo(AlipayModel):
    brand: Optional[str] = None
    city: Optional[str] = None
    hotel_address: Optional[str] = None
    hotel_check_in_time: Optional[str] = None
    hotel_check_out_time: Optional[str] = None
    hotel_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    province: Optional[str] = None
    shop_id: Optional[str] = None
    telephone: Optional[str] = None
