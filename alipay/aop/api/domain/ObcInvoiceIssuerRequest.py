#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObcInvoiceIssuerRequest(AlipayModel):
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    emails: Optional[str] = None
    invoice_title: Optional[str] = None
    invoice_type: Optional[str] = None
    post_code: Optional[str] = None
    registered_address: Optional[str] = None
    registered_phone_no: Optional[str] = None
    source_uid: Optional[str] = None
    tax_no: Optional[str] = None
