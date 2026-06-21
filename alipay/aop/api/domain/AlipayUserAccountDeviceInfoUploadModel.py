#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountDeviceInfoUploadModel(AlipayModel):
    call_back: Optional[str] = None
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    encrypt_type: Optional[str] = None
    extra_info: Optional[str] = None
    params: Optional[str] = None
    request_from: Optional[str] = None
