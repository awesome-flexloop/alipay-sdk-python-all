#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateInfo(AlipayModel):
    certificate_name: Optional[str] = None
    certificate_number: Optional[str] = None
