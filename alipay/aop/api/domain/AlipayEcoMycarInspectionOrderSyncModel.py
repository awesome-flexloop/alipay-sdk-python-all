#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarInspectionOrderSyncModel(AlipayModel):
    create_time: Optional[str] = None
    discount_amount: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_id: Optional[str] = None
    pay_amount: Optional[str] = None
    refund_amount: Optional[str] = None
    sku_name: Optional[str] = None
    status: Optional[str] = None
    store_address: Optional[str] = None
    store_name: Optional[str] = None
    user_id: Optional[str] = None
