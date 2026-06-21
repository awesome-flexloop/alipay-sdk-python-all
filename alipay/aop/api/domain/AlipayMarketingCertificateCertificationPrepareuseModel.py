#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCertificateCertificationPrepareuseModel(AlipayModel):
    code: Optional[str] = None
    cross_order: Optional[str] = None
    encrypted_data: Optional[str] = None
