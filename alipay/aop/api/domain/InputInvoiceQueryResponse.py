#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InputInvoiceOpenApiDTO import InputInvoiceOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceQueryResponse(AlipayModel):
    data: Optional[List[InputInvoiceOpenApiDTO]] = None
    response_code: Optional[str] = None
    response_msg: Optional[str] = None
    succeeded: Optional[str] = None
