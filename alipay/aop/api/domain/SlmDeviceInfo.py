#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SlmDeviceInfo(AlipayModel):
    brand: Optional[str] = None
    platform: Optional[str] = None
    product: Optional[str] = None
    scope: Optional[str] = None
    sn: Optional[str] = None
    support: Optional[str] = None
