#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssistantRedPacketVO import AssistantRedPacketVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RedPacketAssistantMsgContentVO(AlipayModel):
    recommend_text: Optional[str] = None
    red_packet_list: Optional[List[AssistantRedPacketVO]] = None
