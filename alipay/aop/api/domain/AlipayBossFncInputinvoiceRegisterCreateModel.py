#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceRegisterOpenApiDTO import InputInvoiceRegisterOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInputinvoiceRegisterCreateModel(AlipayModel):
    input_invoice_register_open_api_dto: Optional[InputInvoiceRegisterOpenApiDTO] = None
