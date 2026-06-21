#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateRequest(AlipayModel):
    certificate_type: Optional[str] = None
    channel: Optional[str] = None
    materials: Optional[str] = None
    principal_type: Optional[str] = None
    source_id: Optional[str] = None
    value: Optional[str] = None
