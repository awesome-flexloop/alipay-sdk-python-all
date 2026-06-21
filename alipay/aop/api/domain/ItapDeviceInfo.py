#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItapDeviceInfo(AlipayModel):
    fw_version: Optional[str] = None
    hw_version: Optional[str] = None
    manufacturer: Optional[str] = None
    model: Optional[str] = None
    product_name: Optional[str] = None
