#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.domain.ScenicTrafficUserInfo import ScenicTrafficUserInfo
from alipay.aop.api.domain.TrafficProductInfo import TrafficProductInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenicTrafficTicketInfo(AlipayModel):
    check_time: Optional[str] = None
    departure_outer_scenic_id: Optional[str] = None
    destination_outer_scenic_id: Optional[str] = None
    ext_info: Optional[ScenicExtInfo] = None
    ext_infos: Optional[List[ScenicExtInfo]] = None
    passengers: Optional[ScenicTrafficUserInfo] = None
    pic: Optional[str] = None
    product_info: Optional[TrafficProductInfo] = None
    ticket_count: Optional[str] = None
    ticket_name: Optional[str] = None
    ticket_no: Optional[str] = None
    ticket_specs: Optional[str] = None
    ticket_status: Optional[str] = None
    ticket_use_type: Optional[str] = None
    use_end_time: Optional[str] = None
    use_start_time: Optional[str] = None
