#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MBudgetInfo import MBudgetInfo
from alipay.aop.api.domain.MEquityInfo import MEquityInfo
from alipay.aop.api.domain.MExtInfo import MExtInfo
from alipay.aop.api.domain.MPromoConstraint import MPromoConstraint
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MPromoInfo(AlipayModel):
    budget: Optional[MBudgetInfo] = None
    constraint: Optional[MPromoConstraint] = None
    equity_info: Optional[MEquityInfo] = None
    ext_info: Optional[List[MExtInfo]] = None
    out_promo_id: Optional[str] = None
