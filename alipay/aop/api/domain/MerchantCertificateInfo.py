#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantCertificateInfo(AlipayModel):
    back_cert_url: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    cert_url: Optional[str] = None
    gmt_invalid: Optional[str] = None
    gmt_valid: Optional[str] = None
