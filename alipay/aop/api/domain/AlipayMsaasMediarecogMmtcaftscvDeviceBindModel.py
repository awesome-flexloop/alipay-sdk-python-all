#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvDeviceBindModel(AlipayModel):
    device_door_type: Optional[str] = None
    device_id: Optional[str] = None
    dynamic_device: Optional[str] = None
    isv_pid: Optional[str] = None
    isv_tid: Optional[str] = None
    position: Optional[str] = None
    register_type: Optional[str] = None
    weight_device: Optional[str] = None
