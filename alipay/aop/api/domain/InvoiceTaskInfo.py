#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTaskInfo(AlipayModel):
    finish_date: Optional[str] = None
    finish_invoice_amount: Optional[str] = None
    invoice_amount: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_name: Optional[str] = None
    period_begin_date: Optional[str] = None
    period_end_date: Optional[str] = None
    task_id: Optional[str] = None
    task_name: Optional[str] = None
    task_status: Optional[str] = None
    total_pay_amount: Optional[str] = None
    total_refund_amount: Optional[str] = None
