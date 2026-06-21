#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Amount import Amount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitBudgetDTO(AlipayModel):
    amount: Optional[Amount] = None
    budget_type: Optional[str] = None
    count: Optional[str] = None
