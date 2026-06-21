#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantInvoiceInfo(AlipayModel):
    accept_electronic: Optional[str] = None
    address: Optional[str] = None
    auto_invoice: Optional[str] = None
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    mail_address: Optional[AddressInfo] = None
    mail_name: Optional[str] = None
    mail_telephone: Optional[str] = None
    tax_no: Optional[str] = None
    tax_payer_qualification: Optional[str] = None
    tax_payer_valid: Optional[str] = None
    telephone: Optional[str] = None
    title: Optional[str] = None
