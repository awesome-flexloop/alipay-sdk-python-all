#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserBaseInfo(AlipayModel):
    cert_date_invalid: Optional[str] = None
    cert_date_valid: Optional[str] = None
    cert_file_back: Optional[str] = None
    cert_file_front: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    email: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
