#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceExtAttribute import DeviceExtAttribute
from alipay.aop.api.domain.DeviceRecordInfo import DeviceRecordInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderCollaborateDevicebindApplyModel(AlipayModel):
    device_record_files: Optional[List[DeviceRecordInfo]] = None
    device_sn: Optional[str] = None
    ext_params: Optional[DeviceExtAttribute] = None
    out_biz_no: Optional[str] = None
    scene_code: Optional[str] = None
