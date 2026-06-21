#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdFingerprintApplyInitializeModel(AlipayModel):
    auth_type: Optional[str] = None
    ifaa_version: Optional[str] = None
    sec_data: Optional[str] = None
