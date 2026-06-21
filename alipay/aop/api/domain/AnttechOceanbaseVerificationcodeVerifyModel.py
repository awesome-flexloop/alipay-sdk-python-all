#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseVerificationcodeVerifyModel(AlipayModel):
    code: Optional[str] = None
    invalid: Optional[str] = None
    passport_id: Optional[str] = None
    scene: Optional[str] = None
