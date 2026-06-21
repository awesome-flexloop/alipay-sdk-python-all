#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CfbudmacPurchaseApplyInfoDTO import CfbudmacPurchaseApplyInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CfbudmacBizBudgetDTO(AlipayModel):
    available_amount: Optional[str] = None
    biz_apply_info: Optional[List[CfbudmacPurchaseApplyInfoDTO]] = None
    biz_budget_id: Optional[str] = None
    biz_budget_name: Optional[str] = None
    currency: Optional[str] = None
