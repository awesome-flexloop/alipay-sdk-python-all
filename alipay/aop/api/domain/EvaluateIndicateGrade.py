#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EvaluateIndicateGrade(AlipayModel):
    grade_unit: Optional[str] = None
    grade_value: Optional[str] = None
    perfect_value: Optional[str] = None
