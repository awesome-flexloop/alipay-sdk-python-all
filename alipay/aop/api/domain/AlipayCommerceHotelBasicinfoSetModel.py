#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HotelThemeVO import HotelThemeVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelBasicinfoSetModel(AlipayModel):
    checkin_success_image: Optional[str] = None
    enable_member: Optional[str] = None
    enable_order_id_query: Optional[str] = None
    enable_phone_query: Optional[str] = None
    enable_reservation_no_query: Optional[str] = None
    hotel_code: Optional[str] = None
    hotel_description: Optional[str] = None
    hotel_group_code: Optional[str] = None
    hotel_name: Optional[str] = None
    keycard_production_image: Optional[str] = None
    registration_agreement: Optional[str] = None
    registration_sub_title: Optional[str] = None
    room_no_pattern_type: Optional[str] = None
    theme: Optional[HotelThemeVO] = None
