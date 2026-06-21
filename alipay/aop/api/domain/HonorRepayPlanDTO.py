#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HonorRepayPlanTermDTO import HonorRepayPlanTermDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorRepayPlanDTO(AlipayModel):
    apply_no: Optional[str] = None
    budget_type: Optional[str] = None
    current_term: Optional[str] = None
    duerepay: Optional[str] = None
    loan_amount: Optional[str] = None
    non_repayable_desc: Optional[str] = None
    out_order_no: Optional[str] = None
    overdue_amount: Optional[str] = None
    overdue_days: Optional[str] = None
    paydate: Optional[str] = None
    repay_plan_terms: Optional[List[HonorRepayPlanTermDTO]] = None
    status: Optional[str] = None
    support_repay_type: Optional[str] = None
    total_term: Optional[str] = None
