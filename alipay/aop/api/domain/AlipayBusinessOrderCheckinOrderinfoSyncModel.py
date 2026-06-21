#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HotelRoomInfo import HotelRoomInfo
from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderCheckinOrderinfoSyncModel(AlipayModel):
    appid: Optional[str] = None
    check_in_date: Optional[str] = None
    check_in_time: Optional[str] = None
    check_out_date: Optional[str] = None
    check_out_time: Optional[str] = None
    ext_info: Optional[List[ScenicExtInfo]] = None
    guest_name: Optional[str] = None
    has_breakfast: Optional[str] = None
    hotel_name: Optional[str] = None
    member_level: Optional[str] = None
    open_id: Optional[str] = None
    order_create_time: Optional[str] = None
    order_id: Optional[str] = None
    order_source: Optional[str] = None
    order_status: Optional[str] = None
    order_update_time: Optional[str] = None
    outer_hotel_id: Optional[str] = None
    outer_order_id: Optional[str] = None
    remind_link: Optional[str] = None
    room_info: Optional[List[HotelRoomInfo]] = None
    telephone: Optional[str] = None
    uid: Optional[str] = None
