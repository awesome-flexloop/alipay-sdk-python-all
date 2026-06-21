#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TrafficAirticketOrderCommodityInfo import TrafficAirticketOrderCommodityInfo
from alipay.aop.api.domain.TrafficAirticketOrderStopInfo import TrafficAirticketOrderStopInfo
from alipay.aop.api.domain.TrafficAirticketOrderTicketInfo import TrafficAirticketOrderTicketInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficAirticketOrderSegmentInfo(AlipayModel):
    ac_code: Optional[str] = None
    ac_name: Optional[str] = None
    arr_airport_code: Optional[str] = None
    arr_airport_name: Optional[str] = None
    arr_city_code: Optional[str] = None
    arr_city_name: Optional[str] = None
    arr_terminal: Optional[str] = None
    arr_time: Optional[str] = None
    cabin_code: Optional[str] = None
    cabin_name: Optional[str] = None
    commodity_info_list: Optional[List[TrafficAirticketOrderCommodityInfo]] = None
    dep_airport_code: Optional[str] = None
    dep_airport_name: Optional[str] = None
    dep_city_code: Optional[str] = None
    dep_city_name: Optional[str] = None
    dep_terminal: Optional[str] = None
    dep_time: Optional[str] = None
    flight_no: Optional[str] = None
    meal: Optional[str] = None
    plane_model: Optional[str] = None
    segment_order: Optional[str] = None
    stop: Optional[str] = None
    stop_info_list: Optional[List[TrafficAirticketOrderStopInfo]] = None
    ticket_info_list: Optional[List[TrafficAirticketOrderTicketInfo]] = None
