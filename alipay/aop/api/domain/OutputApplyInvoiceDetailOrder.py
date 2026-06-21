#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutputApplyInvoiceDetailOrder(AlipayModel):
    target_invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    target_invoice_note: Optional[str] = None
    target_ip_role_id: Optional[str] = None
