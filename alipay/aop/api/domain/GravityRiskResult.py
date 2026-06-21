#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GravityRiskResult(AlipayModel):
    risk_rank: Optional[str] = None
    risk_tag: Optional[str] = None
