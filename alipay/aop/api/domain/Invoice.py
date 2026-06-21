#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Invoice(AlipayModel):
    email: Optional[str] = None
    invoice_content: Optional[str] = None
    invoice_fee: Optional[str] = None
    invoice_title: Optional[str] = None
    invoice_type: Optional[str] = None
    phone: Optional[str] = None
    receiver: Optional[str] = None
    tax_number: Optional[str] = None
    title_type: Optional[str] = None
