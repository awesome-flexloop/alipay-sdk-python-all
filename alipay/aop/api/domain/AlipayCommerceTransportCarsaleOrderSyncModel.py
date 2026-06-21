#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportCarsaleOrderSyncModel(AlipayModel):
    cancel_reason: Optional[str] = None
    delivery_method: Optional[str] = None
    notice_status: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    seller_partner_id: Optional[str] = None
    seller_price: Optional[str] = None
    user_id: Optional[str] = None
