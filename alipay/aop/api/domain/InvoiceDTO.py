#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceDTO(AlipayModel):
    amount: Optional[str] = None
    approve_date: Optional[str] = None
    approved_by: Optional[str] = None
    archive_no: Optional[str] = None
    archive_status: Optional[str] = None
    biz_id: Optional[str] = None
    confirm_date: Optional[str] = None
    confirm_way: Optional[str] = None
    create_date: Optional[str] = None
    currency: Optional[str] = None
    desc_status: Optional[str] = None
    discard_amount: Optional[str] = None
    distribute_invoice_id: Optional[str] = None
    effect_status: Optional[str] = None
    entry_date: Optional[str] = None
    entry_user: Optional[str] = None
    excluding_tax_amount: Optional[str] = None
    ext_json: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_type: Optional[str] = None
    org_id: Optional[str] = None
    ou_code: Optional[str] = None
    red: Optional[str] = None
    reg_date: Optional[str] = None
    return_by: Optional[str] = None
    return_date: Optional[str] = None
    return_reason: Optional[str] = None
    source_system: Optional[str] = None
    source_unique_no: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_invoice_id: Optional[str] = None
    tax_rate: Optional[str] = None
    tracking_no: Optional[str] = None
    use_amount: Optional[str] = None
    vendor_id: Optional[str] = None
    verify_date: Optional[str] = None
    verify_period: Optional[str] = None
    verify_status: Optional[str] = None
