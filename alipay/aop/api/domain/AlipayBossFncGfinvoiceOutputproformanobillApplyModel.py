#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiProformaInvoiceAddOrder import OpenApiProformaInvoiceAddOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfinvoiceOutputproformanobillApplyModel(AlipayModel):
    proforma_invoice_add_order: Optional[OpenApiProformaInvoiceAddOrder] = None
