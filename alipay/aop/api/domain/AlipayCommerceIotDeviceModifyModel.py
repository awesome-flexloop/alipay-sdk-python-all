#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IotDevice import IotDevice
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDeviceModifyModel(AlipayModel):
    device: Optional[IotDevice] = None
    protocol_supplier_id: Optional[str] = None
    user_id: Optional[str] = None
