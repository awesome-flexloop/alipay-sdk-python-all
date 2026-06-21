#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozDeviceInfo(AlipayModel):
    apdid: Optional[str] = None
    app_name: Optional[str] = None
    app_version: Optional[str] = None
    cid: Optional[str] = None
    h: Optional[str] = None
    imei: Optional[str] = None
    imsi: Optional[str] = None
    ip: Optional[str] = None
    lac: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mac: Optional[str] = None
    mcc: Optional[str] = None
    mnc: Optional[str] = None
    model: Optional[str] = None
    os: Optional[str] = None
    px: Optional[str] = None
    qemu: Optional[str] = None
    release: Optional[str] = None
    ret_code: Optional[str] = None
    root: Optional[str] = None
    rssi: Optional[str] = None
    sdk_name: Optional[str] = None
    sdk_version: Optional[str] = None
    sn: Optional[str] = None
    ssid: Optional[str] = None
    success: Optional[str] = None
    tid: Optional[str] = None
    umid: Optional[str] = None
    utdid: Optional[str] = None
    w: Optional[str] = None
    wireless_mac: Optional[str] = None
