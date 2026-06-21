#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseVoucherInfo(AlipayModel):
    account_id: Optional[str] = None
    consumption_date: Optional[str] = None
    employee_id: Optional[str] = None
    employee_open_id: Optional[str] = None
    extension: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    industry: Optional[str] = None
    is_off_set: Optional[str] = None
    medium: Optional[str] = None
    outer_source_id: Optional[str] = None
    parent_type: Optional[str] = None
    voucher_amount: Optional[str] = None
    voucher_date: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_no: Optional[str] = None
    voucher_state: Optional[str] = None
    voucher_type: Optional[str] = None
