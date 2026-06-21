#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingOrderSyncModel(AlipayModel):
    agent_pid: Optional[str] = None
    car_number: Optional[str] = None
    card_number: Optional[str] = None
    in_duration: Optional[str] = None
    in_time: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    order_time: Optional[str] = None
    out_order_no: Optional[str] = None
    out_parking_id: Optional[str] = None
    out_time: Optional[str] = None
    parking_id: Optional[str] = None
    parking_name: Optional[str] = None
    parking_record_id: Optional[str] = None
    pay_money: Optional[str] = None
    pay_scene: Optional[str] = None
    pay_time: Optional[str] = None
    pay_type: Optional[str] = None
    smid: Optional[str] = None
    user_id: Optional[str] = None
