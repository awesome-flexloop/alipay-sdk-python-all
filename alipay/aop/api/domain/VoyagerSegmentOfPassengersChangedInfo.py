#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoyagerSegmentOfPassengersChangedInfo(AlipayModel):
    arrive_airport_changed: Optional[str] = None
    arrive_time_changed: Optional[str] = None
    depart_airport_changed: Optional[str] = None
    depart_time_changed: Optional[str] = None
    flight_no_changed: Optional[str] = None
    need_confirm_seat: Optional[str] = None
    new_arrive_airport_code: Optional[str] = None
    new_depart_airport_code: Optional[str] = None
    new_depart_time: Optional[str] = None
    new_flight_no: Optional[str] = None
    old_arrive_airport_code: Optional[str] = None
    old_depart_airport_code: Optional[str] = None
    old_depart_time: Optional[str] = None
    old_flight_no: Optional[str] = None
    passenger_name: Optional[str] = None
