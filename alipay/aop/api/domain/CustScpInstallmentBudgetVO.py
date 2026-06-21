#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustScpBillAmtVO import CustScpBillAmtVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustScpInstallmentBudgetVO(AlipayModel):
    can_repay: Optional[str] = None
    due_date: Optional[str] = None
    install_num: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    term_amt_detail: Optional[CustScpBillAmtVO] = None
    term_total_amt: Optional[str] = None
