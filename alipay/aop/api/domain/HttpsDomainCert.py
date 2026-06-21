#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HttpsDomainCert(AlipayModel):
    cert_expiration_time: Optional[str] = None
    cert_sign_time: Optional[str] = None
    description: Optional[str] = None
    domain: Optional[str] = None
    domain_provider: Optional[str] = None
    domain_status: Optional[str] = None
    domain_type: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    open: Optional[str] = None
