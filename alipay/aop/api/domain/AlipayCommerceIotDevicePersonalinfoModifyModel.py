#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IotDevicePersonalInfo import IotDevicePersonalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDevicePersonalinfoModifyModel(AlipayModel):
    device_personal_info: Optional[IotDevicePersonalInfo] = None
    protocol_supplier_id: Optional[str] = None
    user_id: Optional[str] = None
