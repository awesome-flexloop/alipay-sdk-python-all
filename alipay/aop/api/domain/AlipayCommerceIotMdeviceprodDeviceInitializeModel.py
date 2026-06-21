#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotMdeviceprodDeviceInitializeModel(AlipayModel):
    device_sn: Optional[str] = None
    ext_info: Optional[str] = None
    imei: Optional[str] = None
    item_id: Optional[str] = None
    mac: Optional[str] = None
    net_type: Optional[str] = None
    os_version: Optional[str] = None
    plain_text: Optional[str] = None
    sign_info: Optional[str] = None
    supplier_id: Optional[str] = None
