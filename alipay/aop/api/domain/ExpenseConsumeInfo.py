#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseConsumeInfo(AlipayModel):
    account_id: Optional[str] = None
    actual_account_number: Optional[str] = None
    batch_id: Optional[str] = None
    bill_no: Optional[str] = None
    bill_type: Optional[str] = None
    category_name: Optional[str] = None
    consume_amount: Optional[str] = None
    consume_date: Optional[str] = None
    consume_title: Optional[str] = None
    employee_id: Optional[str] = None
    employee_open_id: Optional[str] = None
    merchant_id: Optional[str] = None
    mshop_id: Optional[str] = None
    open_model: Optional[str] = None
    original_voucher_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    p_pay_amount: Optional[str] = None
    payee_name: Optional[str] = None
    project_id: Optional[str] = None
    projiect_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_status: Optional[str] = None
    standard_id: Optional[str] = None
    store_id: Optional[str] = None
    summary_id: Optional[str] = None
    tp_sign: Optional[str] = None
    voucher_id: Optional[str] = None
