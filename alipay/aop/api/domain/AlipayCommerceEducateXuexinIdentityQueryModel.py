#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateXuexinIdentityQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    education_level: Optional[str] = None
    enroll_date: Optional[str] = None
    school_name: Optional[str] = None
    user_name: Optional[str] = None
