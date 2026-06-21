#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TrafficAirticketOrderCommodityInfo import TrafficAirticketOrderCommodityInfo
from alipay.aop.api.domain.TrafficAirticketOrderVoyageInfo import TrafficAirticketOrderVoyageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficAirticketOrderPassengerInfo(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    commodity_info_list: Optional[List[TrafficAirticketOrderCommodityInfo]] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    passenger_uuid: Optional[str] = None
    self: Optional[str] = None
    voyage_info_list: Optional[List[TrafficAirticketOrderVoyageInfo]] = None
