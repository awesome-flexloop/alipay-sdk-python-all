#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TrafficAirticketOrderCommodityInfo import TrafficAirticketOrderCommodityInfo
from alipay.aop.api.domain.TrafficAirticketOrderSegmentInfo import TrafficAirticketOrderSegmentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficAirticketOrderVoyageInfo(AlipayModel):
    commodity_info_list: Optional[List[TrafficAirticketOrderCommodityInfo]] = None
    end_airport_code: Optional[str] = None
    end_airport_name: Optional[str] = None
    end_city_code: Optional[str] = None
    end_city_name: Optional[str] = None
    end_time: Optional[str] = None
    international: Optional[str] = None
    segment_info_list: Optional[List[TrafficAirticketOrderSegmentInfo]] = None
    start_airport_code: Optional[str] = None
    start_airport_name: Optional[str] = None
    start_city_code: Optional[str] = None
    start_city_name: Optional[str] = None
    start_time: Optional[str] = None
    transfer: Optional[str] = None
    voyage_order: Optional[str] = None
