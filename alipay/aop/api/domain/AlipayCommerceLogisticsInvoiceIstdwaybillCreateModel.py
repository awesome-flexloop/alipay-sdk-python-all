#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Invoice import Invoice
from alipay.aop.api.domain.WaybillInvoice import WaybillInvoice
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsInvoiceIstdwaybillCreateModel(AlipayModel):
    invoice: Optional[Invoice] = None
    logistics_code: Optional[str] = None
    out_invoice_request_no: Optional[str] = None
    waybill_invoices: Optional[List[WaybillInvoice]] = None
