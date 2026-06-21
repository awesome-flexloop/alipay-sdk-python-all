#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AliTrustAlipayCert(AlipayModel):
    birthday: Optional[str] = None
    forward_url: Optional[str] = None
    gender: Optional[str] = None
    icon_url: Optional[str] = None
    is_certified: Optional[str] = None
    name: Optional[str] = None
