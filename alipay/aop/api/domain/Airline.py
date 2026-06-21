#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AirlineExtInfo import AirlineExtInfo
from alipay.aop.api.domain.ShareAirline import ShareAirline
from alipay.aop.api.domain.StopInfo import StopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Airline(AlipayModel):
    ac_code: Optional[str] = None
    ac_name: Optional[str] = None
    airline_ext_info: Optional[AirlineExtInfo] = None
    flight_no: Optional[str] = None
    is_share: Optional[str] = None
    is_stop: Optional[str] = None
    plane_model: Optional[str] = None
    plane_model_size: Optional[str] = None
    share_airline: Optional[ShareAirline] = None
    stop_info: Optional[List[StopInfo]] = None
