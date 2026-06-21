#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IotDeviceModel import IotDeviceModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotModelModifyModel(AlipayModel):
    model: Optional[IotDeviceModel] = None
    protocol_supplier_id: Optional[str] = None
