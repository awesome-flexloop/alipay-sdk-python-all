#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SystemPrivacyField(AlipayModel):
    code: Optional[str] = None
    interface_code: Optional[str] = None
    purpose: Optional[str] = None
