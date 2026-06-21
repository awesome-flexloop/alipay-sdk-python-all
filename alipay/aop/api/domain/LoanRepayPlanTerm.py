#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LoanMoneyTypeAmt import LoanMoneyTypeAmt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanRepayPlanTerm(AlipayModel):
    current_term: Optional[str] = None
    paid_amt: Optional[LoanMoneyTypeAmt] = None
    remain_amt: Optional[LoanMoneyTypeAmt] = None
    status: Optional[str] = None
    term_end_date: Optional[str] = None
    term_no: Optional[str] = None
    term_start_date: Optional[str] = None
    total_amt: Optional[LoanMoneyTypeAmt] = None
