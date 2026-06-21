#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TestResult import TestResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndicatorData(AlipayModel):
    absolute: Optional[TestResult] = None
    id: Optional[str] = None
    name: Optional[str] = None
    relative: Optional[TestResult] = None
