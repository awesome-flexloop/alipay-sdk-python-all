#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IotDeviceModel import IotDeviceModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotModellistCreateModel(AlipayModel):
    model_list: Optional[List[IotDeviceModel]] = None
    protocol_supplier_id: Optional[str] = None
