#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceTicketUpdateDTO(AlipayModel):
    action_time: Optional[str] = None
    event_action: Optional[str] = None
    event_content: Optional[str] = None
    event_time: Optional[str] = None
