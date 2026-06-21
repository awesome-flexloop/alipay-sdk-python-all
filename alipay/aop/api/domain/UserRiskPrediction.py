#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserRiskPrediction(AlipayModel):
    phone_recycle_risk_leve: Optional[str] = None
    refused_payment_risk_level: Optional[str] = None
