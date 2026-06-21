#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgentChatInfo import AgentChatInfo
from alipay.aop.api.domain.AgentHotlineInfo import AgentHotlineInfo
from alipay.aop.api.domain.RoleId import RoleId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmAgentCreateModel(AlipayModel):
    answering_mode: Optional[str] = None
    ccs_instance_ids: Optional[str] = None
    chat_configs: Optional[List[AgentChatInfo]] = None
    creator_id: Optional[str] = None
    email: Optional[str] = None
    external_user_id: Optional[str] = None
    hotline_configs: Optional[List[AgentHotlineInfo]] = None
    job_number: Optional[str] = None
    mobile: Optional[str] = None
    nick_name: Optional[str] = None
    real_name: Optional[str] = None
    role_ids: Optional[List[RoleId]] = None
    user_channel: Optional[str] = None
