#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceApplyOpenApi import InvoiceApplyOpenApi
from alipay.aop.api.domain.InvoiceBillItem import InvoiceBillItem
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.domain.OutputApplyInvoiceDetailOrder import OutputApplyInvoiceDetailOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncOutputinvoicePreviewModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_bill_items: Optional[List[InvoiceBillItem]] = None
    invoice_note: Optional[str] = None
    mail_id: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    output_apply_invoice_detail_orders: Optional[List[OutputApplyInvoiceDetailOrder]] = None
    output_invoice_apply_orders: Optional[List[InvoiceApplyOpenApi]] = None
    render_without_rule: Optional[str] = None
    source: Optional[str] = None
