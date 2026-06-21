#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserPayDetail(AlipayModel):
    pay_account: Optional[str] = None
    pay_finish_time: Optional[str] = None
    pay_fund_order_id: Optional[str] = None
    salary_status: Optional[str] = None
    user_bill_no: Optional[str] = None
