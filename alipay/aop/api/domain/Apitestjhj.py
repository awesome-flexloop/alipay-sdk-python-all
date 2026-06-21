#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Apitestjhj(AlipayModel):
    para_a: Optional[str] = None
    para_b: Optional[str] = None
    para_c: Optional[str] = None
    para_d: Optional[str] = None
    para_e: Optional[str] = None
