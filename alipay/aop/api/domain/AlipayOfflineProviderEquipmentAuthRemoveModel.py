#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderEquipmentAuthRemoveModel(AlipayModel):
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_pid: Optional[str] = None
    operator: Optional[str] = None
    operator_id: Optional[str] = None
