#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectCertificateInfo(AlipayModel):
    cert_image: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    effect_time: Optional[str] = None
    expire_time: Optional[str] = None
    legal_person_name: Optional[str] = None
    merchant_name: Optional[str] = None
    register_address: Optional[str] = None
