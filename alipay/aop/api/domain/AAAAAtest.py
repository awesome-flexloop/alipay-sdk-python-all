#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AAAAAtest(AlipayModel):
    a: Optional[str] = None
    a_openid: Optional[str] = None
    b: Optional[str] = None
    b_openid: Optional[str] = None
    e: Optional[str] = None
