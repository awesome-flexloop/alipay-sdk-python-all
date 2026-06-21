#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsInvoiceIstdwaybillQueryModel(AlipayModel):
    logistics_code: Optional[str] = None
    out_invoice_request_no: Optional[str] = None
