#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskBasicInfoVO(AlipayModel):
    risk_policy_value: Optional[str] = None
    risk_scheme_id: Optional[str] = None
