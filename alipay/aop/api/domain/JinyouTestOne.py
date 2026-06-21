#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JinyouTestOne(AlipayModel):
    o_1_n: Optional[str] = None
    o_2_openid: Optional[str] = None
    o_2_y: Optional[str] = None
    o_3_openid: Optional[str] = None
    o_3_y: Optional[str] = None
