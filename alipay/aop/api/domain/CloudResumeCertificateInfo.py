#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudResumeCertificateInfo(AlipayModel):
    certificate_cert_level: Optional[str] = None
    certificate_name: Optional[str] = None
    certificate_send_card_address: Optional[str] = None
    certificate_verify_status: Optional[str] = None
    in_validity_period: Optional[str] = None
