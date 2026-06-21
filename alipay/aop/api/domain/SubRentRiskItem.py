#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubRentRiskItem(AlipayModel):
    risk_desc: Optional[str] = None
    risk_name: Optional[str] = None
    risk_rank: Optional[str] = None
