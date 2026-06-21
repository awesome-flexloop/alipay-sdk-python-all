#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DTAgentChatContent import DTAgentChatContent
from alipay.aop.api.domain.DTAgentSceneParam import DTAgentSceneParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiAgentChatQueryModel(AlipayModel):
    agent_id: Optional[str] = None
    chat_contents: Optional[List[DTAgentChatContent]] = None
    heartbeat_mode: Optional[str] = None
    scene_param: Optional[DTAgentSceneParam] = None
    session_id: Optional[str] = None
