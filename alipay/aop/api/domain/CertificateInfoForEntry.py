#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateInfoForEntry(AlipayModel):
    business_scope: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_pic_url_type: Optional[str] = None
    cert_pic_urls: Optional[str] = None
    cert_type: Optional[str] = None
    gmt_invalid: Optional[str] = None
    gmt_valid: Optional[str] = None
    reg_capital: Optional[str] = None
