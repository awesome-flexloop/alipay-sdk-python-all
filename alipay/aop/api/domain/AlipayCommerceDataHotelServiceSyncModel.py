#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HotelInfo import HotelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataHotelServiceSyncModel(AlipayModel):
    hotel_app_id: Optional[str] = None
    hotel_info: Optional[HotelInfo] = None
    operate_type: Optional[str] = None
    outer_hotel_id: Optional[str] = None
    service_description: Optional[str] = None
    service_id: Optional[str] = None
    service_name: Optional[str] = None
    service_submit_type: Optional[str] = None
    service_url: Optional[str] = None
    source_system: Optional[str] = None
