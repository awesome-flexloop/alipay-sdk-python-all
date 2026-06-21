#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdFingerprintRiskcontrolQueryModel(AlipayModel):
    aaid: Optional[str] = None
    auth_type: Optional[str] = None
    build_model: Optional[str] = None
    device_id: Optional[str] = None
