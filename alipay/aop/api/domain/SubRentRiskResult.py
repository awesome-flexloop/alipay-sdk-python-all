#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubRentRiskItem import SubRentRiskItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubRentRiskResult(AlipayModel):
    base_performance_risk: Optional[SubRentRiskItem] = None
    multi_rent_risk: Optional[SubRentRiskItem] = None
    overdue_risk: Optional[SubRentRiskItem] = None
