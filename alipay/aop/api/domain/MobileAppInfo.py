#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceProductInfo import DeviceProductInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MobileAppInfo(AlipayModel):
    bind_mini_app_count: Optional[str] = None
    mobile_app_id: Optional[str] = None
    mobile_app_name: Optional[str] = None
    mobile_app_sign: Optional[str] = None
    related_product_list: Optional[List[DeviceProductInfo]] = None
