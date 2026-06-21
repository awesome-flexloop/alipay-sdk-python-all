#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudGeneralsaasFaceVerificationInitializeModel(AlipayModel):
    biz_code: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    face_reserve_strategy: Optional[str] = None
    identity_type: Optional[str] = None
    nation: Optional[str] = None
    outer_order_no: Optional[str] = None
    phone_no: Optional[str] = None
