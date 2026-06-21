#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoyagerSegmentOfPassengersInfo(AlipayModel):
    arrive_airport_code: Optional[str] = None
    arrive_city_code: Optional[str] = None
    arrive_terminal: Optional[str] = None
    arrive_time: Optional[str] = None
    cabin_class_code: Optional[str] = None
    depart_airport_code: Optional[str] = None
    depart_city_code: Optional[str] = None
    depart_date: Optional[str] = None
    depart_terminal: Optional[str] = None
    depart_time: Optional[str] = None
    expire_reason: Optional[str] = None
    flight_duration: Optional[str] = None
    flight_no: Optional[str] = None
    journey_index: Optional[str] = None
    passenger_name: Optional[str] = None
    passenger_type: Optional[str] = None
    pnr: Optional[str] = None
    segment_index: Optional[str] = None
    segment_type: Optional[str] = None
    ticket_no: Optional[str] = None
