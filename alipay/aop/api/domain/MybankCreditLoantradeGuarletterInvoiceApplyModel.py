#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayMoneyVO import CreditPayMoneyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeGuarletterInvoiceApplyModel(AlipayModel):
    address: Optional[str] = None
    apply_user_cert_no: Optional[str] = None
    apply_user_name: Optional[str] = None
    bank_card_no: Optional[str] = None
    bank_name: Optional[str] = None
    contact_mobile: Optional[str] = None
    guar_order_no: Optional[str] = None
    invoice_amt: Optional[CreditPayMoneyVO] = None
    invoice_type: Optional[str] = None
    phone: Optional[str] = None
    receive_email: Optional[str] = None
    request_id: Optional[str] = None
