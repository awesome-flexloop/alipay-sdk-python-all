#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignUserInfo(AlipayModel):
    agreement_gmt_create: Optional[str] = None
    agreement_id: Optional[str] = None
    agreement_url: Optional[str] = None
    agreement_version: Optional[str] = None
    face_verification_id: Optional[str] = None
    face_verification_platform: Optional[str] = None
    face_verification_time: Optional[str] = None
    id_card: Optional[str] = None
    real_name: Optional[str] = None
    sign_datetime: Optional[str] = None
