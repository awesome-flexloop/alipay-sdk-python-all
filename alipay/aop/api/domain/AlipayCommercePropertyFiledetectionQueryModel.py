#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyFiledetectionQueryModel(AlipayModel):
    code: Optional[str] = None
    coil_id: Optional[str] = None
    community_id: Optional[str] = None
    end_time: Optional[str] = None
    file_ai_check: Optional[str] = None
    open_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    point_id: Optional[str] = None
    qrcode_check: Optional[str] = None
    serial_no: Optional[str] = None
    start_time: Optional[str] = None
    user_id: Optional[str] = None
