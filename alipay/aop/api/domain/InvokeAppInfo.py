#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceProductInfo import DeviceProductInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvokeAppInfo(AlipayModel):
    invoke_app_id: Optional[str] = None
    invoke_app_logo: Optional[str] = None
    invoke_app_name: Optional[str] = None
    related_product_list: Optional[List[DeviceProductInfo]] = None
