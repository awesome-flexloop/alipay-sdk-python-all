#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FunctionalService import FunctionalService
from alipay.aop.api.domain.JourneyLocation import JourneyLocation
from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.domain.OrderParticipantInfo import OrderParticipantInfo
from alipay.aop.api.domain.OrderShopInfo import OrderShopInfo
from alipay.aop.api.domain.OrderVehicleInfo import OrderVehicleInfo
from alipay.aop.api.domain.SeatInfo import SeatInfo
from alipay.aop.api.domain.UserInfomation import UserInfomation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketOrderInfo(AlipayModel):
    arrival: Optional[JourneyLocation] = None
    content: Optional[str] = None
    departure: Optional[JourneyLocation] = None
    effective_num: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    face_value: Optional[str] = None
    functional_services: Optional[List[FunctionalService]] = None
    invalid_reason: Optional[str] = None
    locations: Optional[List[JourneyLocation]] = None
    merchant_ticket_no: Optional[str] = None
    seat_infos: Optional[List[SeatInfo]] = None
    service_provider: Optional[OrderParticipantInfo] = None
    shops: Optional[List[OrderShopInfo]] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    ticket_create_time: Optional[str] = None
    ticket_modify_time: Optional[str] = None
    ticket_num: Optional[str] = None
    ticket_users: Optional[List[UserInfomation]] = None
    title: Optional[str] = None
    vehicle_info: Optional[OrderVehicleInfo] = None
