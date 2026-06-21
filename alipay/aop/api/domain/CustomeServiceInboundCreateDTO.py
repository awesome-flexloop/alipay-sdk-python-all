#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomeServiceInboundCreateDTO(AlipayModel):
    biz_package_code: Optional[str] = None
    channel_id: Optional[str] = None
    channel_type: Optional[str] = None
    event_action: Optional[str] = None
    event_content: Optional[str] = None
    event_time: Optional[str] = None
    origin_seat_id: Optional[str] = None
    origin_service_uniq_code: Optional[str] = None
    phone_number: Optional[str] = None
    seat_id: Optional[str] = None
    seat_type: Optional[str] = None
    service_uniq_code: Optional[str] = None
    skill_group_id: Optional[str] = None
    skill_group_type: Optional[str] = None
    visitor_id: Optional[str] = None
    visitor_mode: Optional[str] = None
    visitor_type: Optional[str] = None
