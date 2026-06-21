#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Amount import Amount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitBudgetQueryResultDTO(AlipayModel):
    benefit_id: Optional[str] = None
    budget_total_amount: Optional[Amount] = None
    budget_total_count: Optional[str] = None
    budget_type: Optional[str] = None
    remain_amount: Optional[Amount] = None
    remain_count: Optional[str] = None
