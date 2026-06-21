#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceArrivalDTO import InvoiceArrivalDTO
from alipay.aop.api.domain.InvoiceDTO import InvoiceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceSpecificsDTO(AlipayModel):
    invoice_arrival_dtos: Optional[List[InvoiceArrivalDTO]] = None
    invoice_dto: Optional[InvoiceDTO] = None
