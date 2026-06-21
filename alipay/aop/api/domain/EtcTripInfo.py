#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcTripInfo(AlipayModel):
    advance_status: Optional[str] = None
    end_station_name: Optional[str] = None
    out_order_id: Optional[str] = None
    start_station_name: Optional[str] = None
    sub_scene: Optional[str] = None
    sub_type: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_status: Optional[str] = None
    trip_end_time: Optional[str] = None
    trip_id: Optional[str] = None
    trip_start_time: Optional[str] = None
