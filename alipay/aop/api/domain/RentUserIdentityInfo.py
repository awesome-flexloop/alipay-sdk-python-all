#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentUserIdentityInfo(AlipayModel):
    content: Optional[str] = None
    secure_key: Optional[str] = None
