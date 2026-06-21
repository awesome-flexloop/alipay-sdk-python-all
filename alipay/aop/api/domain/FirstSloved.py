#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FirstSloved(AlipayModel):
    agent_alipay_uid: Optional[str] = None
    agent_nickname: Optional[str] = None
    avg_response_length: Optional[str] = None
    backflow_time: Optional[str] = None
    business_name: Optional[str] = None
    business_name_level_2: Optional[str] = None
    call_in_user_type: Optional[str] = None
    cat_name_level_1: Optional[str] = None
    cat_name_level_2: Optional[str] = None
    cat_name_level_3: Optional[str] = None
    first_response_length: Optional[str] = None
    gmt_create: Optional[str] = None
    is_discontinue: Optional[str] = None
    is_first_solved: Optional[str] = None
    is_online_user_speak: Optional[str] = None
    is_send: Optional[str] = None
    report_date: Optional[str] = None
    service_channel: Optional[str] = None
    session_upgrade_time: Optional[str] = None
    session_upgrade_type: Optional[str] = None
    transfer_business_name: Optional[str] = None
    transfer_cat_nam_level_2: Optional[str] = None
    transfer_cat_nam_level_3: Optional[str] = None
    transfer_servive_channel: Optional[str] = None
    transfer_session_id: Optional[str] = None
    transfer_user_order_id: Optional[str] = None
    unresolved_reason: Optional[str] = None
    upgrade_ticket_id: Optional[str] = None
    user_guid: Optional[str] = None
    user_order_id: Optional[str] = None
    user_phone: Optional[str] = None
