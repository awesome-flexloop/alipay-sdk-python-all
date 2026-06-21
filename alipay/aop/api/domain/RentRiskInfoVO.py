#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskItemVO import RiskItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRiskInfoVO(AlipayModel):
    risk_item_list: Optional[List[RiskItemVO]] = None
    risk_type: Optional[str] = None
