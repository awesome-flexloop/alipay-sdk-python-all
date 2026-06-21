#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingChargeinfoSyncModel(AlipayModel):
    business_hours: Optional[str] = None
    car_daylight_advanced_price: Optional[str] = None
    car_daylight_base_price: Optional[str] = None
    car_night_advanced_price: Optional[str] = None
    car_night_base_price: Optional[str] = None
    car_onetime_price: Optional[str] = None
    daily_price_upperbound: Optional[str] = None
    daylight_business_hours: Optional[str] = None
    free_period: Optional[str] = None
    has_charging_pile: Optional[str] = None
    is_charge: Optional[str] = None
    night_business_hours: Optional[str] = None
    parking_id: Optional[str] = None
    parking_space_count: Optional[str] = None
    remark: Optional[str] = None
    truck_daylight_advanced_price: Optional[str] = None
    truck_daylight_base_price: Optional[str] = None
    truck_night_advanced_price: Optional[str] = None
    truck_night_base_price: Optional[str] = None
    truck_onetime_price: Optional[str] = None
