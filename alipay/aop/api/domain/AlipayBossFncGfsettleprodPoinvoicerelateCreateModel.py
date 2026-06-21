#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceOrderRequest import InputInvoiceOrderRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodPoinvoicerelateCreateModel(AlipayModel):
    input_invoice_order_request: Optional[InputInvoiceOrderRequest] = None
