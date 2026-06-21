#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyouTestOne import JinyouTestOne
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JinyouTestTwo(AlipayModel):
    t_1_openid: Optional[str] = None
    t_1_y: Optional[str] = None
    t_2_f: Optional[JinyouTestOne] = None
    t_3_n: Optional[str] = None
