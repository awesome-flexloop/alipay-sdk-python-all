#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiSellerInvoiceInfoOrder(AlipayModel):
    drawer: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_title: Optional[str] = None
    payee: Optional[str] = None
    registered_address: Optional[str] = None
    registered_phone_no: Optional[str] = None
    reviewer: Optional[str] = None
    tax_no: Optional[str] = None
    taxpayer_type: Optional[str] = None
