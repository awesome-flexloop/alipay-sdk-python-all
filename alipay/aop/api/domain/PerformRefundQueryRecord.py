#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PerformRefundQueryRecord(AlipayModel):
    amount: Optional[str] = None
    bill_no: Optional[str] = None
    gmt_refund_pay: Optional[str] = None
    pay_no: Optional[str] = None
    real_amount: Optional[str] = None
    reason: Optional[str] = None
    refund_charge_fee: Optional[str] = None
    refund_error_info: Optional[str] = None
    request_id: Optional[str] = None
    status: Optional[str] = None
