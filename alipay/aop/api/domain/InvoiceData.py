#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceData(AlipayModel):
    buyer_invoice_title: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_amount_currency: Optional[str] = None
    invoice_apply_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_material: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_open_date: Optional[str] = None
    invoice_status: Optional[str] = None
    mail_status: Optional[str] = None
    open_api_id: Optional[str] = None
    out_side_download_url: Optional[str] = None
