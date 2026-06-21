#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceOrderRequest(AlipayModel):
    buyer_inst_id: Optional[str] = None
    currency_code: Optional[str] = None
    exclude_tax_invoice_amt: Optional[str] = None
    invoice_amt: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_material: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_receive_date: Optional[str] = None
    invoice_source: Optional[str] = None
    invoice_type: Optional[str] = None
    operator: Optional[str] = None
    out_bill_no: Optional[str] = None
    out_bill_type: Optional[str] = None
    relate_amount: Optional[str] = None
    relate_tax_amt: Optional[str] = None
    seller_ip_role_id: Optional[str] = None
    source: Optional[str] = None
    tax_amt: Optional[str] = None
    tax_rate: Optional[str] = None
