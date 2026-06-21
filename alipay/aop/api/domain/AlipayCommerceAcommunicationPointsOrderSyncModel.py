#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationPointsOrderSyncModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    inst_order_id: Optional[str] = None
    item_code: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    order_time: Optional[str] = None
    points_count: Optional[str] = None
