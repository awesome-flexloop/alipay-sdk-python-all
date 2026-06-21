#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingOrderPayModel(AlipayModel):
    after_pay_order: Optional[str] = None
    agent_id: Optional[str] = None
    billing_duration: Optional[str] = None
    body: Optional[str] = None
    car_number: Optional[str] = None
    car_number_color: Optional[str] = None
    in_duration: Optional[str] = None
    in_time: Optional[str] = None
    is_advance: Optional[str] = None
    out_parking_id: Optional[str] = None
    out_time: Optional[str] = None
    out_trade_no: Optional[str] = None
    parking_id: Optional[str] = None
    pay_scene: Optional[str] = None
    pay_version: Optional[str] = None
    seller_id: Optional[str] = None
    seller_logon_id: Optional[str] = None
    serial_no: Optional[str] = None
    subject: Optional[str] = None
    total_fee: Optional[str] = None
