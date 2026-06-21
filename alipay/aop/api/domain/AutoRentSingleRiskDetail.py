#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AutoRentSingleRiskDetail(AlipayModel):
    risk_desc: Optional[str] = None
    risk_level: Optional[str] = None
    risk_score: Optional[str] = None
    source: Optional[str] = None
