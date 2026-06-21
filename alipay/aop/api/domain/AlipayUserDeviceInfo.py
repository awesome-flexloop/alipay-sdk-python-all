#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDeviceInfo(AlipayModel):
    ext_info: Optional[str] = None
    imei: Optional[str] = None
    ip: Optional[str] = None
    mac: Optional[str] = None
    os_name: Optional[str] = None
    os_version: Optional[str] = None
