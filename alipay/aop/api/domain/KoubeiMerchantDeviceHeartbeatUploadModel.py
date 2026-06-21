#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMerchantDeviceHeartbeatUploadModel(AlipayModel):
    app_info: Optional[str] = None
    exception_info: Optional[str] = None
    extend_info: Optional[str] = None
    hardware_version: Optional[str] = None
    isv_app_id: Optional[str] = None
    isv_pid: Optional[str] = None
    isv_server_time: Optional[str] = None
    lbs: Optional[str] = None
    lbs_type: Optional[str] = None
    mac: Optional[str] = None
    manufacturer: Optional[str] = None
    network_ip: Optional[str] = None
    network_name: Optional[str] = None
    network_type: Optional[str] = None
    product: Optional[str] = None
    shop_id: Optional[str] = None
    sn_id: Optional[str] = None
    soft_version: Optional[str] = None
    sys_type: Optional[str] = None
    sys_version: Optional[str] = None
    time: Optional[str] = None
