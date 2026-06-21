#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceAttr import DeviceAttr
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceStatusInfo(AlipayModel):
    battery_percent: Optional[str] = None
    device_attrs: Optional[List[DeviceAttr]] = None
    sn: Optional[str] = None
    status: Optional[str] = None
