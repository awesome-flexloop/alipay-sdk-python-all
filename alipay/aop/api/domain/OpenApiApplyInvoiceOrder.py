#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceBillItem import InvoiceBillItem
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiApplyInvoiceOrder(AlipayModel):
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_bill_items: Optional[List[InvoiceBillItem]] = None
    invoice_note: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    operator: Optional[str] = None
    operator_type: Optional[str] = None
    source: Optional[str] = None
