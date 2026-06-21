#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeLoanarRepayModel(AlipayModel):
    cust_iprole_id: Optional[str] = None
    date: Optional[str] = None
    loan_ar_no: Optional[str] = None
    prin_amt: Optional[str] = None
    request_id: Optional[str] = None
