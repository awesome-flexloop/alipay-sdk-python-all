#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceExtAttribute import DeviceExtAttribute
from alipay.aop.api.domain.DeviceRecordInfo import DeviceRecordInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotDeviceBindBaseInfo(AlipayModel):
    device_bind_status: Optional[str] = None
    device_record_files: Optional[List[DeviceRecordInfo]] = None
    device_sn: Optional[str] = None
    ext_params: Optional[DeviceExtAttribute] = None
