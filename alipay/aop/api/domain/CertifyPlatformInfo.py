#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertifyPlatformInfo(AlipayModel):
    certify_platform_name: Optional[str] = None
    certify_platform_url: Optional[str] = None
