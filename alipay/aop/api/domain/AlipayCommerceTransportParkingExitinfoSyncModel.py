#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportParkingExitinfoSyncModel(AlipayModel):
    exit_name: Optional[str] = None
    exit_number: Optional[str] = None
    is_encrypt_plate_no: Optional[str] = None
    open_appid: Optional[str] = None
    open_id: Optional[str] = None
    out_serial_no: Optional[str] = None
    out_time: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    service_url: Optional[str] = None
