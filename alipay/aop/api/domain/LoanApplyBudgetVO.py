#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BudgetVO import BudgetVO
from alipay.aop.api.domain.LoanTerm import LoanTerm
from alipay.aop.api.domain.RepayPlanTermVO import RepayPlanTermVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanApplyBudgetVO(AlipayModel):
    apply_amt: Optional[str] = None
    apply_date: Optional[str] = None
    apply_receipt_no: Optional[str] = None
    budget: Optional[BudgetVO] = None
    current_term: Optional[str] = None
    current_term_repay_date: Optional[str] = None
    loan_term: Optional[LoanTerm] = None
    repay_plan_term_list: Optional[List[RepayPlanTermVO]] = None
