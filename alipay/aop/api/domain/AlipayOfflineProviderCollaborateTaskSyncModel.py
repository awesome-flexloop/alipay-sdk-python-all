#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderCollaborateTaskSyncModel(AlipayModel):
    delivery_completed: Optional[str] = None
    delivery_completion_date: Optional[str] = None
    first_sales_date: Optional[str] = None
    order_transaction: Optional[str] = None
    out_merchant_id: Optional[str] = None
    printer_connected: Optional[str] = None
    shop_id: Optional[str] = None
    task_id: Optional[str] = None
    uploaded_product_count: Optional[str] = None
