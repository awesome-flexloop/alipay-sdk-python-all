#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskpluscoreRiskQueryResult(AlipayModel):
    info_code: Optional[str] = None
    risk_desc: Optional[str] = None
    risk_type: Optional[str] = None
    risk_value: Optional[str] = None
