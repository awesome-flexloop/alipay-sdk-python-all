#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsurancePeriod(AlipayModel):
    period: Optional[str] = None
    period_unit: Optional[str] = None
