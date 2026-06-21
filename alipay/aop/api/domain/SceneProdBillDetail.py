#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneProdBillDetail(AlipayModel):
    bill_type: Optional[str] = None
    clear_date: Optional[str] = None
    currency: Optional[str] = None
    discount_amt: Optional[str] = None
    due_date: Optional[str] = None
    int_amt: Optional[str] = None
    other_amt: Optional[str] = None
    overdue_days: Optional[str] = None
    paid_int_amt: Optional[str] = None
    paid_other_amt: Optional[str] = None
    paid_pen_amt: Optional[str] = None
    paid_prin_amt: Optional[str] = None
    paid_total_amt: Optional[str] = None
    pen_amt: Optional[str] = None
    prin_amt: Optional[str] = None
    real_repay_date: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
    term: Optional[str] = None
    term_end_date: Optional[str] = None
    term_start_date: Optional[str] = None
    total_amt: Optional[str] = None
