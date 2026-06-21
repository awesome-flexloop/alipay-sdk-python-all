#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiApplyInvoiceOrder import OpenApiApplyInvoiceOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncOutputinvoiceApplyPreviewModel(AlipayModel):
    open_api_apply_invoice_orders: Optional[List[OpenApiApplyInvoiceOrder]] = None
