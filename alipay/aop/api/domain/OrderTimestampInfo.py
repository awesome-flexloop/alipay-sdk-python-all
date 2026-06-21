#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderTimestampInfo(AlipayModel):
    order_cancel_time: Optional[str] = None
    order_close_time: Optional[str] = None
    order_create_time: Optional[str] = None
    order_deliver_time: Optional[str] = None
    order_finish_time: Optional[str] = None
    order_last_update_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    order_receive_time: Optional[str] = None
