#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepayPlanTermVO(AlipayModel):
    int_bal: Optional[str] = None
    ovd_int_penalty_bal: Optional[str] = None
    ovd_prin_penalty_bal: Optional[str] = None
    paid_int_amt: Optional[str] = None
    paid_ovd_int_penalty_amt: Optional[str] = None
    paid_ovd_prin_penalty_amt: Optional[str] = None
    paid_prin_amt: Optional[str] = None
    prin_bal: Optional[str] = None
    repay_amt_total: Optional[str] = None
    status: Optional[str] = None
    term_end_date: Optional[str] = None
    term_no: Optional[str] = None
