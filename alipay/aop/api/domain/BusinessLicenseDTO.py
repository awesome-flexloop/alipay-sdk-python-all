#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessLicenseDTO(AlipayModel):
    cert_mobile: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_pic: Optional[str] = None
    cert_type: Optional[str] = None
    date_limitation: Optional[str] = None
