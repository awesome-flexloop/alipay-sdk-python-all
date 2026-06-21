#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryInvoiceVerifyModel(AlipayModel):
    check_code: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_kind: Optional[str] = None
    invoice_no: Optional[str] = None
