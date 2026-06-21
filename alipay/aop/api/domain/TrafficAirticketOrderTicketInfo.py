#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TrafficAirticketOrderCommodityInfo import TrafficAirticketOrderCommodityInfo
from alipay.aop.api.domain.TrafficAirticketOrderShareInfo import TrafficAirticketOrderShareInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficAirticketOrderTicketInfo(AlipayModel):
    arr_airport_code: Optional[str] = None
    arr_airport_name: Optional[str] = None
    arr_city_code: Optional[str] = None
    arr_city_name: Optional[str] = None
    arr_time: Optional[str] = None
    commodity_info_list: Optional[List[TrafficAirticketOrderCommodityInfo]] = None
    dep_airport_code: Optional[str] = None
    dep_airport_name: Optional[str] = None
    dep_city_code: Optional[str] = None
    dep_city_name: Optional[str] = None
    dep_time: Optional[str] = None
    international: Optional[str] = None
    ori_ticket_uuid: Optional[str] = None
    share: Optional[str] = None
    share_info: Optional[TrafficAirticketOrderShareInfo] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    ticket_no: Optional[str] = None
    ticket_order: Optional[str] = None
    ticket_type: Optional[str] = None
    ticket_uuid: Optional[str] = None
