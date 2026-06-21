#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOutputInvoiceVO import OpenApiOutputInvoiceVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiInvoiceMixInfoVO(AlipayModel):
    output_invoices: Optional[List[OpenApiOutputInvoiceVO]] = None
    preview_order_id: Optional[str] = None
