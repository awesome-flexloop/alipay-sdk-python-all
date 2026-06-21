#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertCommissionClausePercentage(AlipayModel):
    commission_rate_end: Optional[str] = None
    commission_rate_start: Optional[str] = None
    max_limit_end: Optional[str] = None
    max_limit_start: Optional[str] = None
