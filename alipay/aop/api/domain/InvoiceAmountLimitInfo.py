#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceAmountLimitInfo(AlipayModel):
    amount_limit: Optional[str] = None
    invoice_kind: Optional[str] = None
    month_amount_limit: Optional[str] = None
