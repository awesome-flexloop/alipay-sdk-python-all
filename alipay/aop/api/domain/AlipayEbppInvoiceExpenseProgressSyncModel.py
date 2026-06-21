#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpenseProgressSyncModel(AlipayModel):
    apply_id: Optional[str] = None
    business_time: Optional[str] = None
    expense_detail_url: Optional[str] = None
    expense_order_no: Optional[str] = None
    expense_tax_no: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_no: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
