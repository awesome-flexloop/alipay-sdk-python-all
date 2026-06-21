#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeviceServiceBaseVO import DeviceServiceBaseVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceServiceVO(AlipayModel):
    device_service_base: Optional[DeviceServiceBaseVO] = None
    parent_base: Optional[DeviceServiceBaseVO] = None
    service_key: Optional[str] = None
    version_no: Optional[str] = None
