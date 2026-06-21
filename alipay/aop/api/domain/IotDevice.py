#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotDevice(AlipayModel):
    bluetooth_mac: Optional[str] = None
    control_url: Optional[str] = None
    device_id: Optional[str] = None
    device_name: Optional[str] = None
    model_id: Optional[str] = None
    sn: Optional[str] = None
    wifi_mac: Optional[str] = None
