#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RelateInputInvoiceOrderDTO import RelateInputInvoiceOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodInvoicerelateCreateModel(AlipayModel):
    relate_input_invoice_order_dto: Optional[RelateInputInvoiceOrderDTO] = None
