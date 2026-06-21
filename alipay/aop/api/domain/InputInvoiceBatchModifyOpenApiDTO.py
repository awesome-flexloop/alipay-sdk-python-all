#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InputInvoiceModifyOpenApiDTO import InputInvoiceModifyOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceBatchModifyOpenApiDTO(AlipayModel):
    input_invoice_modify_open_api_dto_list: Optional[List[InputInvoiceModifyOpenApiDTO]] = None
    operator: Optional[str] = None
    platform_code: Optional[str] = None
    request_no: Optional[str] = None
