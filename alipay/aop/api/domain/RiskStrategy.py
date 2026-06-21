#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskStrategy(AlipayModel):
    has_detail: Optional[str] = None
    risk_level: Optional[str] = None
    strategy_hit_flag: Optional[str] = None
    strategy_id: Optional[str] = None
    strategy_name: Optional[str] = None
    strategy_value: Optional[str] = None
    strategy_value_status: Optional[str] = None
    strategy_value_type: Optional[str] = None
