#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GateDeviceInfo(AlipayModel):
    gate_supplier_code: Optional[str] = None
    sys_device_id: Optional[str] = None
