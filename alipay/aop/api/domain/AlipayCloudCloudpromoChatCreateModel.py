#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChatExtraParams import ChatExtraParams
from alipay.aop.api.domain.MediaContent import MediaContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoChatCreateModel(AlipayModel):
    agent_id: Optional[str] = None
    agent_version: Optional[str] = None
    business_data: Optional[str] = None
    conversation_id: Optional[str] = None
    extra_params: Optional[ChatExtraParams] = None
    inc_access_id: Optional[str] = None
    load_test: Optional[str] = None
    media_contents: Optional[List[MediaContent]] = None
    question: Optional[str] = None
    retry: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
