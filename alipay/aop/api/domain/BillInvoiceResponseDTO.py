#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceAllResponseDTO import InvoiceAllResponseDTO
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillInvoiceResponseDTO(AlipayModel):
    bill_relate_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice: Optional[InvoiceAllResponseDTO] = None
