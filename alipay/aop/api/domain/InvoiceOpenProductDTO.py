#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceOpenProductDTO(AlipayModel):
    invoice_kind: Optional[str] = None
    isv_code: Optional[str] = None
    product_code: Optional[str] = None
    serv_end_time: Optional[str] = None
    serv_start_time: Optional[str] = None
