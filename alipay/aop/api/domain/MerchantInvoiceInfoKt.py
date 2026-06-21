#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AddressInfoKt import AddressInfoKt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantInvoiceInfoKt(AlipayModel):
    accept_electronic: Optional[str] = None
    address: Optional[str] = None
    auto_invoice: Optional[str] = None
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    mail_address: Optional[AddressInfoKt] = None
    mail_name: Optional[str] = None
    mail_telephone: Optional[str] = None
    tax_no: Optional[str] = None
    tax_payer_qualification: Optional[str] = None
    tax_payer_valid: Optional[str] = None
    telephone: Optional[str] = None
    title: Optional[str] = None
