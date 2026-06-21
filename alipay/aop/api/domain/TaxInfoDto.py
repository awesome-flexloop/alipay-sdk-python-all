#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaxInfoDto(AlipayModel):
    address: Optional[str] = None
    bank_name: Optional[str] = None
    effective_date: Optional[str] = None
    invoice_title: Optional[str] = None
    org_id: Optional[str] = None
    phone_no: Optional[str] = None
    tax_no: Optional[str] = None
    type: Optional[str] = None
    type_desc: Optional[str] = None
