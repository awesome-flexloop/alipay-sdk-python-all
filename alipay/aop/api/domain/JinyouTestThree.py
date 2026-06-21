#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyouTestTwo import JinyouTestTwo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JinyouTestThree(AlipayModel):
    th_1_f: Optional[JinyouTestTwo] = None
    th_2_n: Optional[str] = None
    th_3_n: Optional[str] = None
