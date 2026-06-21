#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceCertifyOpenApiDTO(AlipayModel):
    invoice_ids: Optional[str] = None
    operator: Optional[str] = None
    platform_code: Optional[str] = None
    request_no: Optional[str] = None
