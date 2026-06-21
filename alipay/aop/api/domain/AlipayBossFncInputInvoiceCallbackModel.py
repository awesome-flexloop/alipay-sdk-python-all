#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceCallbackOpenApiOrder import InputInvoiceCallbackOpenApiOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInputInvoiceCallbackModel(AlipayModel):
    input_invoice_callback_open_api_order: Optional[InputInvoiceCallbackOpenApiOrder] = None
