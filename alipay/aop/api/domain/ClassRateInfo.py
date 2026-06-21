#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ClassRateInfo(AlipayModel):
    grade: Optional[str] = None
    grade_desc: Optional[str] = None
    rate: Optional[str] = None
    rate_amount: Optional[str] = None
