#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScalesActivationCodeDeviceInfo(AlipayModel):
    activation_code: Optional[str] = None
    activation_type: Optional[str] = None
    biz_tid: Optional[str] = None
    isv_tid: Optional[str] = None
    modified_time: Optional[str] = None
