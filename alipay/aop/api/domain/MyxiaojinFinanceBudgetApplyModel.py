#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CfbudmacApplyBizBudgetRequest import CfbudmacApplyBizBudgetRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MyxiaojinFinanceBudgetApplyModel(AlipayModel):
    apply_biz_budget_request_list: Optional[List[CfbudmacApplyBizBudgetRequest]] = None
    idempotent_id: Optional[str] = None
