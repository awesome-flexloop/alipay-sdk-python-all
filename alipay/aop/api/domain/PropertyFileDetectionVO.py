#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PropertyFileDetectionVO(AlipayModel):
    code: Optional[str] = None
    coil_id: Optional[str] = None
    community_id: Optional[str] = None
    create_time: Optional[str] = None
    file_ai_check: Optional[str] = None
    file_ai_check_reason: Optional[str] = None
    file_id: Optional[str] = None
    file_url: Optional[str] = None
    open_id: Optional[str] = None
    point_id: Optional[str] = None
    qrcode_check: Optional[str] = None
    qrcode_check_reason: Optional[str] = None
    serial_no: Optional[str] = None
    sign_in_id: Optional[str] = None
    user_id: Optional[str] = None
