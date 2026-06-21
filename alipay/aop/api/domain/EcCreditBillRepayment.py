#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcCreditBillRepayment(AlipayModel):
    bank_loan_no: Optional[str] = None
    currency: Optional[str] = None
    loan_balance: Optional[str] = None
    loan_out_biz_no: Optional[str] = None
    repay_capital: Optional[str] = None
    repay_date: Optional[str] = None
    repay_interest: Optional[str] = None
    repay_status: Optional[str] = None
