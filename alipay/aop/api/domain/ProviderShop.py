#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProviderShop(AlipayModel):
    business_hours: Optional[str] = None
    business_weeks: Optional[str] = None
    detail_address: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    shop_area: Optional[str] = None
    shop_name: Optional[str] = None
    shop_phone_num: Optional[str] = None
