#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeVendorpayDevicedataUploadModel(AlipayModel):
    app_package_name: Optional[str] = None
    ext_info: Optional[str] = None
    imei: Optional[str] = None
    imsi: Optional[str] = None
    mac: Optional[str] = None
    machine_type: Optional[str] = None
    phone_sys_version: Optional[str] = None
    public_key: Optional[str] = None
    tidsource: Optional[str] = None
    uuid: Optional[str] = None
    vendor: Optional[str] = None
