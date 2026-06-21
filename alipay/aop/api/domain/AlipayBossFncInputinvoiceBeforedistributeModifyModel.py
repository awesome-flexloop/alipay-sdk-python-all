#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceBatchModifyOpenApiDTO import InputInvoiceBatchModifyOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInputinvoiceBeforedistributeModifyModel(AlipayModel):
    input_invoice_batch_modify_open_api_dto: Optional[InputInvoiceBatchModifyOpenApiDTO] = None
