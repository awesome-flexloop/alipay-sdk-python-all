#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInshealthcareprodRecordUploadModel(AlipayModel):
    cid: Optional[str] = None
    device_battery: Optional[str] = None
    device_sn: Optional[str] = None
    device_type: Optional[str] = None
    device_user: Optional[str] = None
    lac: Optional[str] = None
    meal: Optional[str] = None
    measure_time: Optional[str] = None
    measure_value: Optional[str] = None
    mnc: Optional[str] = None
