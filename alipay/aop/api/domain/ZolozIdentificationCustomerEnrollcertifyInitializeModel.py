#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozIdentificationCustomerEnrollcertifyInitializeModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_scene_name: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    face_type: Optional[str] = None
    has_welcome_page: Optional[str] = None
    metainfo: Optional[str] = None
    mobile: Optional[str] = None
    user_id: Optional[str] = None
