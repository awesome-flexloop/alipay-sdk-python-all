#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdFingerprintVerifyInitializeModel(AlipayModel):
    ifaa_version: Optional[str] = None
    sec_data: Optional[str] = None
    token: Optional[str] = None
