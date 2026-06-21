#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApInvoiceBillLinkOrderRequest import ApInvoiceBillLinkOrderRequest
from alipay.aop.api.domain.ApInvoiceOrderRequest import ApInvoiceOrderRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncApinvoiceBatchAddModel(AlipayModel):
    ap_invoice_bill_link_orders: Optional[List[ApInvoiceBillLinkOrderRequest]] = None
    ap_invoice_order_list: Optional[List[ApInvoiceOrderRequest]] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    operator_type: Optional[str] = None
    personal_tax_loss_rate: Optional[str] = None
