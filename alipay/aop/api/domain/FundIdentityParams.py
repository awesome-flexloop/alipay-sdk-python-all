#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundIdentityParams(AlipayModel):
    identity: Optional[str] = None
    identity_hash: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
