#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCardOrderSyncModel(AlipayModel):
    activation_time: Optional[str] = None
    biz_time: Optional[str] = None
    biz_type: Optional[str] = None
    card_id: Optional[str] = None
    channel: Optional[str] = None
    customer_id: Optional[str] = None
    order_id: Optional[str] = None
    order_time: Optional[str] = None
    phone: Optional[str] = None
    pid: Optional[str] = None
    uid: Optional[str] = None
    user_open_id: Optional[str] = None
