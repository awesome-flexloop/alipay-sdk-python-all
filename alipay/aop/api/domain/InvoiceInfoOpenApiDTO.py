#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceInfoOpenApiDTO(AlipayModel):
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    company_name: Optional[str] = None
    ou_code: Optional[str] = None
    registered_address: Optional[str] = None
    registered_phone_no: Optional[str] = None
    tax_no: Optional[str] = None
    taxpayer_type: Optional[str] = None
