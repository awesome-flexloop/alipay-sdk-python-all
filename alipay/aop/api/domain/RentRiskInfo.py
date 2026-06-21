#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRiskInfo(AlipayModel):
    risk_result: Optional[str] = None
    risk_result_desc: Optional[str] = None
    risk_sense: Optional[str] = None
