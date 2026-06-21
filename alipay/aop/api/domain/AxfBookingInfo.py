#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AxfBookingInfo(AlipayModel):
    booking_create_time: Optional[str] = None
    booking_date: Optional[str] = None
    booking_id: Optional[str] = None
    card_id: Optional[str] = None
    end_time: Optional[str] = None
    nick: Optional[str] = None
    out_booking_id: Optional[str] = None
    phone: Optional[str] = None
    remark: Optional[str] = None
    service_id: Optional[str] = None
    shop_id: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    technician_id: Optional[str] = None
