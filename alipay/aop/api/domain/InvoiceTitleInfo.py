#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTitleInfo(AlipayModel):
    accept_electronic: Optional[str] = None
    address: Optional[str] = None
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    ip_role_type: Optional[str] = None
    operator: Optional[str] = None
    tax_no: Optional[str] = None
    tax_payer_quali_valid: Optional[str] = None
    tax_payer_qualification: Optional[str] = None
    telephone: Optional[str] = None
    title: Optional[str] = None
