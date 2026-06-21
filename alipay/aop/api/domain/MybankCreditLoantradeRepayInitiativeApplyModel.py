#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Account import Account
from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeRepayInitiativeApplyModel(AlipayModel):
    loan_ar_no: Optional[str] = None
    repay_account: Optional[Account] = None
    repay_amount: Optional[str] = None
    repay_amount_strategy: Optional[str] = None
    repay_customer: Optional[Member] = None
    repay_date: Optional[str] = None
    request_id: Optional[str] = None
    trans_memo: Optional[str] = None
