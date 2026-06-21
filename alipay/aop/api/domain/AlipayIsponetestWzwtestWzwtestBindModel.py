#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TestDemoWzw import TestDemoWzw
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIsponetestWzwtestWzwtestBindModel(AlipayModel):
    complex_1: Optional[TestDemoWzw] = None
    number_c: Optional[str] = None
    number_d: Optional[str] = None
    string: Optional[str] = None
    string_a: Optional[str] = None
    string_b: Optional[str] = None
