#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceResponseDTO(AlipayModel):
    exclude_tax_invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_rcv_date: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_type: Optional[str] = None
    invoice_type_name: Optional[str] = None
    tax_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    tax_rate: Optional[str] = None
