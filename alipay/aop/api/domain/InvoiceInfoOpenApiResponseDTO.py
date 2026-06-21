#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceInfoOpenApiDTO import InvoiceInfoOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceInfoOpenApiResponseDTO(AlipayModel):
    invoice_info_open_api_dto_list: Optional[List[InvoiceInfoOpenApiDTO]] = None
