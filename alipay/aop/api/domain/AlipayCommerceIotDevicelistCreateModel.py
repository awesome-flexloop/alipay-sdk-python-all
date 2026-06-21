#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IotDevice import IotDevice
from alipay.aop.api.domain.IotDevicePersonalInfo import IotDevicePersonalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDevicelistCreateModel(AlipayModel):
    device_list: Optional[List[IotDevice]] = None
    device_personal_info_list: Optional[List[IotDevicePersonalInfo]] = None
    protocol_supplier_id: Optional[str] = None
    user_id: Optional[str] = None
