#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceInfo(AlipayModel):
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    dv_sn: Optional[str] = None
    manufacturer: Optional[str] = None
    product_model: Optional[str] = None
