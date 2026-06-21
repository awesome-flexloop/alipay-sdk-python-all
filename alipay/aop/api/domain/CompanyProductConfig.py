#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyProductConfig(AlipayModel):
    invite_suppliers_after_order_confirm: Optional[str] = None
    invoice_kind: Optional[str] = None
    order_audit: Optional[str] = None
    tax_method: Optional[str] = None
    tax_rate: Optional[str] = None
