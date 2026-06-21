#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskVerifyidentityVoiceprintUploadModel(AlipayModel):
    data_type_name: Optional[str] = None
    device_id: Optional[str] = None
    device_info: Optional[str] = None
    device_version: Optional[str] = None
    time_stamp: Optional[str] = None
