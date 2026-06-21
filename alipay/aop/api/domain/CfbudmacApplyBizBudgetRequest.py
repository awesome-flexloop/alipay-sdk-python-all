#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CfbudmacApplyBizBudgetRequest(AlipayModel):
    amount: Optional[str] = None
    amount_type: Optional[str] = None
    biz_budget_apply_code: Optional[str] = None
    biz_date: Optional[str] = None
    biz_name: Optional[str] = None
    biz_type: Optional[str] = None
    biz_uk_id: Optional[str] = None
    currency_code: Optional[str] = None
    time_zone: Optional[str] = None
