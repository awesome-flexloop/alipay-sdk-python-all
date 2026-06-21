#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BreakCosts(AlipayModel):
    break_costs_rate: Optional[str] = None
    break_costs_type: Optional[str] = None
