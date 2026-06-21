#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceCallbackOpenApiDTO import InputInvoiceCallbackOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInputinvoiceDistributeCallbackModel(AlipayModel):
    input_invoice_callback_open_api_dto: Optional[InputInvoiceCallbackOpenApiDTO] = None
