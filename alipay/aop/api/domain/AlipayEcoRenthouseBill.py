#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthouseBill(AlipayModel):
    bill_amount: Optional[str] = None
    bill_create_time: Optional[str] = None
    bill_desc: Optional[str] = None
    bill_no: Optional[str] = None
    bill_status: Optional[str] = None
    bill_type: Optional[str] = None
    deadline_date: Optional[str] = None
    deduction_amount: Optional[str] = None
    discount_amount: Optional[str] = None
    end_date: Optional[str] = None
    lease_no: Optional[str] = None
    memo: Optional[str] = None
    min_pay_amount: Optional[str] = None
    paid_amount: Optional[str] = None
    pay_lock: Optional[str] = None
    pay_lock_memo: Optional[str] = None
    pay_status: Optional[str] = None
    pay_time: Optional[str] = None
    start_date: Optional[str] = None
