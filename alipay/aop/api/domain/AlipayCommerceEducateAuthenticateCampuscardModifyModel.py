#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateAuthenticateCampuscardModifyModel(AlipayModel):
    campus: Optional[str] = None
    campus_no: Optional[str] = None
    card_no: Optional[str] = None
    card_status: Optional[str] = None
    card_type: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    chip_no: Optional[str] = None
    email: Optional[str] = None
    expire_at: Optional[str] = None
    ext_info: Optional[str] = None
    gender: Optional[str] = None
    image_base_64: Optional[str] = None
    image_date: Optional[str] = None
    isv_short_code: Optional[str] = None
    mobile_no: Optional[str] = None
    name: Optional[str] = None
    organization: Optional[str] = None
    school_name: Optional[str] = None
    school_stdcode: Optional[str] = None
    short_code: Optional[str] = None
