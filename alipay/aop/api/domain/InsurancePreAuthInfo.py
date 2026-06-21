#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsurancePreAuthInfo(AlipayModel):
    apply_time: Optional[str] = None
    pre_auth_quota: Optional[str] = None
