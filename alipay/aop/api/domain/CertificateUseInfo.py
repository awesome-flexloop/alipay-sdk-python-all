#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateUseInfo(AlipayModel):
    code: Optional[str] = None
    encrypted_code: Optional[str] = None
    use_count: Optional[str] = None
