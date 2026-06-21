#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssistantRedPacketVO(AlipayModel):
    crowd_type: Optional[str] = None
    red_packet_id: Optional[str] = None
    visible_users: Optional[str] = None
