#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CfbudmacBizBudgetApplyAmountDTO(AlipayModel):
    biz_budget_apply_code: Optional[str] = None
    consumed_amount: Optional[str] = None
    consumed_amount_currency: Optional[str] = None
    remain_amount: Optional[str] = None
    remain_amount_currency: Optional[str] = None
