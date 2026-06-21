#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyouTestFour import JinyouTestFour
from alipay.aop.api.domain.JinyouTestThree import JinyouTestThree
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JinyouTestFive(AlipayModel):
    f_1_f: Optional[JinyouTestFour] = None
    f_2_f: Optional[JinyouTestThree] = None
    f_3_openid: Optional[str] = None
    f_3_y: Optional[str] = None
    f_4_n: Optional[str] = None
