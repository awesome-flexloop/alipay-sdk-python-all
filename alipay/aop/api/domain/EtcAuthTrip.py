#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcAuthTrip(AlipayModel):
    end_station_name: Optional[str] = None
    end_station_time: Optional[str] = None
    out_waybill_no: Optional[str] = None
    pay_time: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    start_station_name: Optional[str] = None
    start_station_time: Optional[str] = None
    sub_scene: Optional[str] = None
    total_amount: Optional[str] = None
    trade_id: Optional[str] = None
    waybill_no: Optional[str] = None
