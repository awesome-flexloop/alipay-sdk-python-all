#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalAnttechAmpAigcApplyModel(AlipayModel):
    context: Optional[str] = None
    device_id: Optional[str] = None
    device_id_type: Optional[str] = None
    height: Optional[str] = None
    mode: Optional[str] = None
    param_data: Optional[str] = None
    request_id: Optional[str] = None
    social_code: Optional[str] = None
    style: Optional[str] = None
    width: Optional[str] = None
