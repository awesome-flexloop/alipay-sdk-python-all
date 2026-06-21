#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VerticalRiskVO(AlipayModel):
    fulfillment_capacity_level: Optional[str] = None
    mediary_risk_level: Optional[str] = None
    ongoing_rent_level: Optional[str] = None
