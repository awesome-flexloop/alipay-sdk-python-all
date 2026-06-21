#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DataBillResult(AlipayModel):
    activity_name: Optional[str] = None
    activity_type: Optional[str] = None
    bank_bill_no: Optional[str] = None
    bank_code: Optional[str] = None
    bank_name: Optional[str] = None
    branch_name: Optional[str] = None
    pay_date: Optional[str] = None
    pay_time: Optional[str] = None
    real_pay_amt: Optional[str] = None
    trade_total_amt: Optional[str] = None
    transaction_type: Optional[str] = None
    user_trd_cnt_rank: Optional[str] = None
