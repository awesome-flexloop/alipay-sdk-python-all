#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertCommissionClausePercentageResponse(AlipayModel):
    commission_rate: Optional[str] = None
    max_limit: Optional[str] = None
