#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EscrowLicense(AlipayModel):
    cert_expired_date: Optional[str] = None
    cert_mobile: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    legal_person_cert_expired_date: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    legal_person_cert_type: Optional[str] = None
    legal_person_mobile: Optional[str] = None
    legal_person_real_name: Optional[str] = None
    license_address: Optional[str] = None
    real_name: Optional[str] = None
