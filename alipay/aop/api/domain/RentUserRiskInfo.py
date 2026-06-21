#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentUserRiskInfo(AlipayModel):
    comprehensive_risk_level: Optional[str] = None
    premium_user_recommend: Optional[str] = None
