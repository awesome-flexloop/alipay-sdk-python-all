#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ETCTripItemDto(AlipayModel):
    end_station_name: Optional[str] = None
    end_time: Optional[str] = None
    item_amount: Optional[str] = None
    item_category: Optional[str] = None
    out_trip_id: Optional[str] = None
    start_station_name: Optional[str] = None
    start_time: Optional[str] = None
