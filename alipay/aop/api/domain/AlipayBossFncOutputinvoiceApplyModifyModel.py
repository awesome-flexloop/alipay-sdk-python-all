#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOutputInvoicePreviewedOrder import OpenApiOutputInvoicePreviewedOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncOutputinvoiceApplyModifyModel(AlipayModel):
    operator: Optional[str] = None
    output_invoice_previewed_orders: Optional[List[OpenApiOutputInvoicePreviewedOrder]] = None
    preview_order_id: Optional[str] = None
