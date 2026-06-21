#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaxiOrder(AlipayModel):
    business_order_no: Optional[str] = None
    car_no: Optional[str] = None
    driver_name: Optional[str] = None
    driver_open_id: Optional[str] = None
    driver_user_id: Optional[str] = None
    end_trip_time: Optional[str] = None
    start_trip_time: Optional[str] = None
    tele_no: Optional[str] = None
