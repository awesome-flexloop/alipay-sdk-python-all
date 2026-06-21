#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyouTestFive import JinyouTestFive
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppXuanyitestQueryModel(AlipayModel):
    o_1_openid: Optional[str] = None
    o_1_y: Optional[str] = None
    o_2_n: Optional[str] = None
    o_3_f: Optional[JinyouTestFive] = None
