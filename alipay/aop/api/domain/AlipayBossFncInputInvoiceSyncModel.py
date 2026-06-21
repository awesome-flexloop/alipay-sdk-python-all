#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SyncInvoiceOpenApiOrder import SyncInvoiceOpenApiOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInputInvoiceSyncModel(AlipayModel):
    sync_invoice_open_api_order: Optional[SyncInvoiceOpenApiOrder] = None
