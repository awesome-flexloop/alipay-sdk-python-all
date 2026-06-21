#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskHufuAuthCreateModel(AlipayModel):
    callback: Optional[str] = None
    policy: Optional[str] = None
    serial: Optional[str] = None
    strategies: Optional[str] = None
    uid: Optional[str] = None
    user: Optional[str] = None
