#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PerformBill(AlipayModel):
    alloc_status: Optional[str] = None
    bill_amount: Optional[str] = None
    bill_no: Optional[str] = None
    chargeoff_status: Optional[str] = None
    gmt_alloc: Optional[str] = None
    gmt_chargeoff_finish: Optional[str] = None
    gmt_chargeoff_start: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_pay: Optional[str] = None
    gmt_refund: Optional[str] = None
    gmt_settle: Optional[str] = None
    out_no: Optional[str] = None
    pay_amount: Optional[str] = None
    settle_status: Optional[str] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None
