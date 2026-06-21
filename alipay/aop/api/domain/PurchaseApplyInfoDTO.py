#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PurchaseApplyInfoDTO(AlipayModel):
    account_code: Optional[str] = None
    begin_cycle: Optional[str] = None
    biz_budget_apply_code: Optional[str] = None
    biz_budget_id: Optional[str] = None
    biz_type: Optional[str] = None
    budget_strategy: Optional[str] = None
    currency: Optional[str] = None
    end_cycle: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    pool_code: Optional[str] = None
    remain_amount: Optional[str] = None
    status: Optional[str] = None
    use: Optional[str] = None
