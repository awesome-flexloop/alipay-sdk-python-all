#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectSupportCredentials(AlipayModel):
    city: Optional[str] = None
    city_code: Optional[str] = None
    district: Optional[str] = None
    district_code: Optional[str] = None
    merchant_type: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
    store_address: Optional[str] = None
    store_door_img: Optional[str] = None
    store_inner_img: Optional[str] = None
    store_name: Optional[str] = None
