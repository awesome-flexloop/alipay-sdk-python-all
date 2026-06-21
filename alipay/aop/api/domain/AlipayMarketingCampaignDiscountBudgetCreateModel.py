#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignDiscountBudgetCreateModel(AlipayModel):
    biz_from: Optional[str] = None
    fund_type: Optional[str] = None
    gmt_end: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_budget_no: Optional[str] = None
    publisher_logon_id: Optional[str] = None
    total_amount: Optional[str] = None
