#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceBillResponseDTO(AlipayModel):
    apply_relative_id: Optional[str] = None
    arrangement_no: Optional[str] = None
    bill_no: Optional[str] = None
    bill_type: Optional[str] = None
    customer_name: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    invaccept_receivable_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invaccept_relevant_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_receivable_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_received_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    issued_paid_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    kp_no: Optional[str] = None
    paid_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    payable_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    settle_status: Optional[str] = None
    tax_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    to_pay_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    un_invoice_received_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    wroteoff_amount: Optional[MultiCurrencyMoneyOpenApi] = None
