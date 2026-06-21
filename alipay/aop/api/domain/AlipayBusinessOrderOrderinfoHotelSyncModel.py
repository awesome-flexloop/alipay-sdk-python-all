#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Passenger import Passenger
from alipay.aop.api.domain.Room import Room
from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderOrderinfoHotelSyncModel(AlipayModel):
    amount: Optional[str] = None
    appid: Optional[str] = None
    booker: Optional[Passenger] = None
    cancel_rule_description: Optional[str] = None
    cancel_rule_name: Optional[str] = None
    check_in_date: Optional[str] = None
    check_in_time: Optional[str] = None
    check_out_date: Optional[str] = None
    check_out_time: Optional[str] = None
    discount_amount: Optional[str] = None
    ext_info: Optional[List[ScenicExtInfo]] = None
    membership_card_template_id: Optional[str] = None
    membership_grade: Optional[str] = None
    open_id: Optional[str] = None
    order_create_time: Optional[str] = None
    order_id: Optional[str] = None
    order_link: Optional[str] = None
    order_source: Optional[str] = None
    order_status: Optional[str] = None
    order_update_time: Optional[str] = None
    outer_hotel_id: Optional[str] = None
    outer_order_id: Optional[str] = None
    pid: Optional[str] = None
    plan_check_in_date: Optional[str] = None
    rooms: Optional[List[Room]] = None
    trade_id: Optional[str] = None
    uid: Optional[str] = None
