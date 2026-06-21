#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyInfoPersonApplyModel(AlipayModel):
    address: Optional[str] = None
    biz_from: Optional[str] = None
    cert_expired_date: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    certificate_id: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    face_url: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    province: Optional[str] = None
    sex: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
    verso_url: Optional[str] = None
