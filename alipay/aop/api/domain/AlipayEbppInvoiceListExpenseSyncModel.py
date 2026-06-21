#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceElementStatusSyncOpenModel import InvoiceElementStatusSyncOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceListExpenseSyncModel(AlipayModel):
    business_time: Optional[str] = None
    expense_order_no: Optional[str] = None
    expense_tax_no: Optional[str] = None
    invoice_element_list: Optional[List[InvoiceElementStatusSyncOpenModel]] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
