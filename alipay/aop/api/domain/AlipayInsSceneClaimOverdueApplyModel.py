#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsClaimOverdueBizData import InsClaimOverdueBizData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimOverdueApplyModel(AlipayModel):
    biz_data: Optional[InsClaimOverdueBizData] = None
    claim_no: Optional[str] = None
    out_account_no: Optional[str] = None
    out_order_id: Optional[str] = None
    overdue_amount: Optional[str] = None
    partner_org_id: Optional[str] = None
    policy_no: Optional[str] = None
    product_plan_id: Optional[str] = None
