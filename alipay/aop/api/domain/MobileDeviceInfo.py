#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MobileDeviceInfo(AlipayModel):
    imei: Optional[str] = None
    mobile_brand: Optional[str] = None
    mobile_type: Optional[str] = None
