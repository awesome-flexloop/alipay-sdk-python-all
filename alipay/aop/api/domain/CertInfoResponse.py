#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertInfoResponse(AlipayModel):
    cert_name: Optional[str] = None
    cert_number: Optional[str] = None
    cert_type: Optional[str] = None
    uid: Optional[str] = None
