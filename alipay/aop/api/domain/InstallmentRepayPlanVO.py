#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BillTermAmountVO import BillTermAmountVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentRepayPlanVO(AlipayModel):
    due_date: Optional[str] = None
    payed_amount: Optional[BillTermAmountVO] = None
    payed_date: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    term_amount: Optional[BillTermAmountVO] = None
    term_num: Optional[str] = None
    total_amount: Optional[str] = None
