#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CredentialsFraudData(AlipayModel):
    device_identifier: Optional[str] = None
    is_biometric_capable: Optional[str] = None
    user_identifier: Optional[str] = None
