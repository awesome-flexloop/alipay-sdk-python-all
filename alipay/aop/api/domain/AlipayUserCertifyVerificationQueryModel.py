#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyVerificationQueryModel(AlipayModel):
    age: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    far: Optional[str] = None
    gender_score: Optional[str] = None
    portrait: Optional[str] = None
    portrait_auth_rect: Optional[str] = None
    scene_code: Optional[str] = None
