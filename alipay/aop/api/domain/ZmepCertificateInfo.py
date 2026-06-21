#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepCertificateInfo(AlipayModel):
    authority: Optional[str] = None
    certificate_no: Optional[str] = None
    certificate_type: Optional[str] = None
    expire_date: Optional[str] = None
    issue_date: Optional[str] = None
    valid: Optional[str] = None
