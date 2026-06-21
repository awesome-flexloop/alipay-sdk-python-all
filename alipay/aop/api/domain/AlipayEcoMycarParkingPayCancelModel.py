#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParkingOrderPromo import ParkingOrderPromo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingPayCancelModel(AlipayModel):
    in_time: Optional[str] = None
    out_order_no: Optional[str] = None
    out_serial_no: Optional[str] = None
    out_time: Optional[str] = None
    parking_id: Optional[str] = None
    pay_scene: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    promo: Optional[ParkingOrderPromo] = None
    seller_id: Optional[str] = None
    serial_no: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
