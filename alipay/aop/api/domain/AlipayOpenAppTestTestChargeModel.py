#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenidComplex import OpenidComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppTestTestChargeModel(AlipayModel):
    a: Optional[str] = None
    b: Optional[str] = None
    c: Optional[str] = None
    complex_param: Optional[OpenidComplex] = None
    d: Optional[str] = None
