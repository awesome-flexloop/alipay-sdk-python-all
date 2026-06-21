#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenCertifyIdentityParam(AlipayModel):
    cert_digest: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    facial_picture_front: Optional[str] = None
    identity_type: Optional[str] = None
    open_id: Optional[str] = None
    phone_no: Optional[str] = None
    user_id: Optional[str] = None
