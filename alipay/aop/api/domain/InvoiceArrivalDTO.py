#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceArrivalDetailDTO import InvoiceArrivalDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceArrivalDTO(AlipayModel):
    invoice_arrival_detail_dtos: Optional[List[InvoiceArrivalDetailDTO]] = None
    invoice_bill_id: Optional[str] = None
    invoice_bill_no: Optional[str] = None
    use_amount: Optional[str] = None
    wht_amount: Optional[str] = None
    wht_rate: Optional[str] = None
