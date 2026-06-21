#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInvoiceBatchqueryModel(AlipayModel):
    apply_order_id: Optional[str] = None
    buyer_invoice_title: Optional[str] = None
    buyer_ipid: Optional[str] = None
    buyer_ipids: Optional[str] = None
    buyer_iprole_id: Optional[str] = None
    buyer_iprole_ids: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_channel: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_create_date_begin: Optional[str] = None
    invoice_create_date_end: Optional[str] = None
    invoice_ids: Optional[str] = None
    invoice_material: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_open_date_begin: Optional[str] = None
    invoice_open_date_end: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_types: Optional[str] = None
    is_online: Optional[str] = None
    is_red: Optional[str] = None
    mail_status: Optional[str] = None
    monthly_bill_no: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    tracking_no: Optional[str] = None
