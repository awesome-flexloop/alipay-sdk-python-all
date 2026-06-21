#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosOrderDeviceInfoVO(AlipayModel):
    device_amt: Optional[str] = None
    device_status: Optional[str] = None
    device_type: Optional[str] = None
    device_version: Optional[str] = None
    implement_status: Optional[str] = None
    service_status: Optional[str] = None
    shop_id: Optional[str] = None
    sn_no: Optional[str] = None
    warehouse_id: Optional[str] = None
    warehouse_type: Optional[str] = None
