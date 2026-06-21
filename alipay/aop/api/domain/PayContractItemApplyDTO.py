#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayContractItemApplyDTO(AlipayModel):
    invoice_received_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    issued_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    item_no: Optional[str] = None
    item_type: Optional[str] = None
    need_audit: Optional[str] = None
    need_invoice: Optional[str] = None
    paid_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    pay_ref_type: Optional[str] = None
    pay_term: Optional[str] = None
    pay_term_type: Optional[str] = None
    payable_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    payment_amount: Optional[str] = None
    payment_type: Optional[str] = None
    phase: Optional[str] = None
    status: Optional[str] = None
    terms: Optional[str] = None
