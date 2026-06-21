#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcInboundSeatEventModel(AlipayModel):
    event_time: Optional[str] = None
    seat_biz_action: Optional[str] = None
    seat_current_load: Optional[str] = None
    seat_id: Optional[str] = None
    seat_id_type: Optional[str] = None
    seat_max_load: Optional[str] = None
    seat_service_status: Optional[str] = None
    seat_sign_channel: Optional[str] = None
    service_channel: Optional[str] = None
    skill_group_id_type: Optional[str] = None
    skill_group_ids: Optional[str] = None
    tnt_inst_id: Optional[str] = None
