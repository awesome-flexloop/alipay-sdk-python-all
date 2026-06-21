#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IotDevicePrincipal import IotDevicePrincipal
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotMdeviceprodDeviceUnbindModel(AlipayModel):
    biz_tid: Optional[str] = None
    device_sn: Optional[str] = None
    identify_type: Optional[str] = None
    principal: Optional[List[IotDevicePrincipal]] = None
    supplier_id: Optional[str] = None
