#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateAuthenticateCampuscardCreateModel(AlipayModel):
    campus: Optional[str] = None
    campus_no: Optional[str] = None
    card_type: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    expire_at: Optional[str] = None
    ext_info: Optional[str] = None
    gender: Optional[str] = None
    isv_short_code: Optional[str] = None
    organization: Optional[str] = None
    school_name: Optional[str] = None
    school_stdcode: Optional[str] = None
    user_name: Optional[str] = None
