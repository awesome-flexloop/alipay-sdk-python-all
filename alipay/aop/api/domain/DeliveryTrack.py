#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HealthServiceTimeslot import HealthServiceTimeslot
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryTrack(AlipayModel):
    arrive_timeslot: Optional[HealthServiceTimeslot] = None
    courier_latitude: Optional[str] = None
    courier_longitude: Optional[str] = None
    courier_name: Optional[str] = None
    courier_phone: Optional[str] = None
    receiver_latitude: Optional[str] = None
    receiver_longitude: Optional[str] = None
    remaining_delivery_minutes: Optional[str] = None
    remaining_distance_km: Optional[str] = None
    shop_latitude: Optional[str] = None
    shop_longitude: Optional[str] = None
