#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasSmsCodeVerifyModel(AlipayModel):
    phone_num_encrypt: Optional[str] = None
    scene: Optional[str] = None
    sms_code: Optional[str] = None
