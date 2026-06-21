#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryInfo(AlipayModel):
    city_code: Optional[str] = None
    consignee: Optional[str] = None
    contact_phone: Optional[str] = None
    detail_address: Optional[str] = None
    district_code: Optional[str] = None
    province_code: Optional[str] = None
    zip_code: Optional[str] = None
