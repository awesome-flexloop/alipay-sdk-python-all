#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceUkDTO import InvoiceUkDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceApplyStatusNotifyModel(AlipayModel):
    apply_id: Optional[str] = None
    apply_status: Optional[str] = None
    invoice_uks: Optional[List[InvoiceUkDTO]] = None
    message: Optional[str] = None
