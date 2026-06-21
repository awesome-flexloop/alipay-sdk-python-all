#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenBudget import OpenBudget
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenFundInfo(AlipayModel):
    budget: Optional[OpenBudget] = None
    ceiling_amount: Optional[str] = None
    display_account: Optional[str] = None
    fund_account: Optional[str] = None
    fund_mode: Optional[str] = None
    fund_provider: Optional[str] = None
    fund_ratio: Optional[str] = None
    fund_related_id: Optional[str] = None
    fund_source_type: Optional[str] = None
    fund_type: Optional[str] = None
    item_ceiling_amount: Optional[str] = None
    item_merchant_subsidy_rounding_mode: Optional[str] = None
    minitrans_account: Optional[str] = None
    point_budget_code: Optional[str] = None
    recharge_freeze_code: Optional[str] = None
    recharge_type: Optional[str] = None
    refund_account: Optional[str] = None
    refund_funding_priority: Optional[str] = None
