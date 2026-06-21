#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FamilyArchiveDetail(AlipayModel):
    address: Optional[str] = None
    archive_id: Optional[str] = None
    area: Optional[str] = None
    birthday: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    city: Optional[str] = None
    desensitized_logon_id: Optional[str] = None
    desensitized_real_name: Optional[str] = None
    email: Optional[str] = None
    gender: Optional[str] = None
    mobile: Optional[str] = None
    profession: Optional[str] = None
    province: Optional[str] = None
    real_name: Optional[str] = None
    role: Optional[str] = None
    zip: Optional[str] = None
