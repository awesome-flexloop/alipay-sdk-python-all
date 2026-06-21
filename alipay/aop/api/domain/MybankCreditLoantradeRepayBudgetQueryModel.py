#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeRepayBudgetQueryModel(AlipayModel):
    apply_repay_prin: Optional[str] = None
    budget_type: Optional[str] = None
    can_repay_flag: Optional[str] = None
    ext_data: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    loan_ar_no: Optional[str] = None
    repay_scene: Optional[str] = None
