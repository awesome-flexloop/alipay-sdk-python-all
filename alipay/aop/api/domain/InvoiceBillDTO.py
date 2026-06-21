#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceBillDTO(AlipayModel):
    amount: Optional[str] = None
    arrival_amount: Optional[str] = None
    bill_cycle: Optional[str] = None
    bill_desc: Optional[str] = None
    bill_type: Optional[str] = None
    billable_type: Optional[str] = None
    biz_document_no: Optional[str] = None
    biz_id: Optional[str] = None
    confirmed_arrival_amount: Optional[str] = None
    currency: Optional[str] = None
    deduct_amount: Optional[str] = None
    detail_ids: Optional[str] = None
    discharge_amount: Optional[str] = None
    ext_json: Optional[str] = None
    gmt_create: Optional[str] = None
    id: Optional[str] = None
    invoice_bill_no: Optional[str] = None
    ou_code: Optional[str] = None
    pre_invoice_bill_no: Optional[str] = None
    red: Optional[str] = None
    related_document_no: Optional[str] = None
    source_id: Optional[str] = None
    sync_status: Optional[str] = None
    tax_rate: Optional[str] = None
    temp_arrival_amount: Optional[str] = None
    vendor_id: Optional[str] = None
    vendor_user_id: Optional[str] = None
