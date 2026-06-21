#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NatrualPersonInvoiceAmountMonthly(AlipayModel):
    invoice_total_amount_monthly: Optional[str] = None
    month: Optional[str] = None
