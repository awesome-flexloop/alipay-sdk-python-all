#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BookingInfoDTO(AlipayModel):
    booking_time: Optional[str] = None
    check_in_date: Optional[str] = None
    check_in_time: Optional[str] = None
    check_out_date: Optional[str] = None
    check_out_time: Optional[str] = None
    confirm_booking_time: Optional[str] = None
    customer_service_mobile: Optional[str] = None
    deadline: Optional[str] = None
    have_stay_time: Optional[str] = None
    refund_rule: Optional[str] = None
    room_num: Optional[str] = None
