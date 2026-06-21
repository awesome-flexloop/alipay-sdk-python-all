#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TestResult(AlipayModel):
    c_i_lower: Optional[str] = None
    c_i_upper: Optional[str] = None
    diff: Optional[str] = None
    p_val: Optional[str] = None
    significance: Optional[str] = None
    value: Optional[str] = None
