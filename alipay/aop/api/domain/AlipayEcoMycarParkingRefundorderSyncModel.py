#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingRefundorderSyncModel(AlipayModel):
    car_number: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    out_refund_no: Optional[str] = None
    refund_money: Optional[str] = None
    refund_time: Optional[str] = None
    user_id: Optional[str] = None
