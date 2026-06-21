#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArInvoiceReturnOrderDetailOpenApiResponse(AlipayModel):
    attach_urls: Optional[str] = None
    auth: Optional[str] = None
    creator: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_type: Optional[str] = None
    last_moder: Optional[str] = None
    order_no: Optional[str] = None
    re_invoice_code: Optional[str] = None
    re_invoice_id: Optional[str] = None
    re_invoice_no: Optional[str] = None
    red_notice_no: Optional[str] = None
    return_order_detail_id: Optional[str] = None
