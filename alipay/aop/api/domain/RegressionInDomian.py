#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegressionInDomian(AlipayModel):
    a_test_a: Optional[str] = None
    bb: Optional[str] = None
    cc: Optional[str] = None
    input_b: Optional[str] = None
