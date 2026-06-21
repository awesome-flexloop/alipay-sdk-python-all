#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentScheduleLog(AlipayModel):
    agent_id: Optional[str] = None
    agent_name: Optional[str] = None
    create_time: Optional[str] = None
    duration: Optional[str] = None
    end_time: Optional[str] = None
    external_user_no: Optional[str] = None
    id: Optional[str] = None
    last_status: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
