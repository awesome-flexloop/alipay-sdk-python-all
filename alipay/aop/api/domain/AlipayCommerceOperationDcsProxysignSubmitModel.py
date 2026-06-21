#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationDcsProxysignSubmitModel(AlipayModel):
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    shop_address: Optional[str] = None
    shop_city_code: Optional[str] = None
    shop_contact: Optional[str] = None
    shop_contact_phone: Optional[str] = None
    shop_district_code: Optional[str] = None
    shop_name: Optional[str] = None
    shop_province_code: Optional[str] = None
