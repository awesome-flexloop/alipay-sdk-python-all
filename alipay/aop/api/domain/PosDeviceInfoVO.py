#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosDeviceInfoVO(AlipayModel):
    decive_software_name: Optional[str] = None
    device_app_cnt: Optional[str] = None
    device_app_flow: Optional[str] = None
    device_app_list: Optional[str] = None
    device_company_name: Optional[str] = None
    device_flow: Optional[str] = None
    device_ip: Optional[str] = None
    device_mac: Optional[str] = None
    device_os_version: Optional[str] = None
    device_status: Optional[str] = None
    device_type: Optional[str] = None
    device_version: Optional[str] = None
    gmt_activate: Optional[str] = None
    gmt_login: Optional[str] = None
    gmt_production: Optional[str] = None
    gmt_send: Optional[str] = None
    gmt_unbundling: Optional[str] = None
    gmt_update: Optional[str] = None
    isv_name: Optional[str] = None
    isv_pid: Optional[str] = None
    shop_id: Optional[str] = None
    sn_no: Optional[str] = None
