#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInvoiceReturnorderBatchqueryModel(AlipayModel):
    apply_date_begin: Optional[str] = None
    apply_date_end: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_open_date_begin: Optional[str] = None
    invoice_open_date_end: Optional[str] = None
    invoice_types: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    order_nos: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    return_reason_types: Optional[str] = None
    source: Optional[str] = None
    tracking_no: Optional[str] = None
