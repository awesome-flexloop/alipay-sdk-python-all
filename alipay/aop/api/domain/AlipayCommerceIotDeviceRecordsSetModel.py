#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceExtParams import DeviceExtParams
from alipay.aop.api.domain.DeviceRecordFile import DeviceRecordFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDeviceRecordsSetModel(AlipayModel):
    device_record_files: Optional[List[DeviceRecordFile]] = None
    ext_params: Optional[DeviceExtParams] = None
    scene_code: Optional[str] = None
    scene_params: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
