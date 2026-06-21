#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceBillItem import InvoiceBillItem
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncOutputinvoiceApplyApplyModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_bill_items: Optional[InvoiceBillItem] = None
    invoice_note: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    source: Optional[str] = None
