#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelEmployeeLoginCertifyModel(AlipayModel):
    device_id: Optional[str] = None
    device_platform: Optional[str] = None
    hotel_code: Optional[str] = None
    hotel_group_code: Optional[str] = None
    name: Optional[str] = None
