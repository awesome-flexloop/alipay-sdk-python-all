#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceSpecificsDTO import InvoiceSpecificsDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsmartpayInvoiceserviceCreateModel(AlipayModel):
    entry_by: Optional[str] = None
    invoice_specifics_dtos: Optional[List[InvoiceSpecificsDTO]] = None
    is_batch: Optional[str] = None
    test_mode: Optional[str] = None
