#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FxiaoInvoiceDetail import FxiaoInvoiceDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaokeCreateInvoiceRequest(AlipayModel):
    email_attachments: Optional[str] = None
    first_year_warranty_end_date: Optional[str] = None
    first_year_warranty_start_date: Optional[str] = None
    fxiao_invoice_detail: Optional[List[FxiaoInvoiceDetail]] = None
    general_agency_order_no: Optional[str] = None
    invoice_owner: Optional[str] = None
    name: Optional[str] = None
    quotation_no: Optional[str] = None
