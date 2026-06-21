#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceCertifyOpenApiDTO import InputInvoiceCertifyOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInputinvoiceOnlineCertifyModel(AlipayModel):
    input_invoice_certify_open_api_dto: Optional[InputInvoiceCertifyOpenApiDTO] = None
