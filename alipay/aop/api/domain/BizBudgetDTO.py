#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PurchaseApplyInfoDTO import PurchaseApplyInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizBudgetDTO(AlipayModel):
    available_amount: Optional[str] = None
    biz_apply_info: Optional[List[PurchaseApplyInfoDTO]] = None
    biz_budget_id: Optional[str] = None
    biz_budget_name: Optional[str] = None
    currency: Optional[str] = None
