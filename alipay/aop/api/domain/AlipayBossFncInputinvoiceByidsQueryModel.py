#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceQueryByIdsOpenApiDTO import InputInvoiceQueryByIdsOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInputinvoiceByidsQueryModel(AlipayModel):
    input_invoice_query_by_ids_open_api_dto: Optional[InputInvoiceQueryByIdsOpenApiDTO] = None
