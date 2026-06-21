#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgentChatInfo import AgentChatInfo
from alipay.aop.api.domain.AgentHotlineInfo import AgentHotlineInfo
from alipay.aop.api.domain.RoleId import RoleId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentVO(AlipayModel):
    answering_mode: Optional[str] = None
    avatar: Optional[str] = None
    ccs_instance_ids: Optional[str] = None
    chat_config: Optional[List[AgentChatInfo]] = None
    create_time: Optional[str] = None
    creator_id: Optional[str] = None
    dingtalk_user_id: Optional[str] = None
    email: Optional[str] = None
    external_id: Optional[str] = None
    hotline_config: Optional[List[AgentHotlineInfo]] = None
    id: Optional[str] = None
    job_number: Optional[str] = None
    last_login_time: Optional[str] = None
    mobile: Optional[str] = None
    nick_name: Optional[str] = None
    profile: Optional[str] = None
    real_name: Optional[str] = None
    role_ids: Optional[List[RoleId]] = None
    status: Optional[str] = None
    type: Optional[str] = None
    update_time: Optional[str] = None
    updater_id: Optional[str] = None
