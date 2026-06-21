#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiModalInputsRequest import MultiModalInputsRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudNextbuilderAgentChatGenerateModel(AlipayModel):
    agent_id: Optional[str] = None
    config_version: Optional[str] = None
    inputs: Optional[str] = None
    latitude: Optional[str] = None
    llm_thinking: Optional[str] = None
    longitude: Optional[str] = None
    multi_modal_inputs: Optional[MultiModalInputsRequest] = None
    outer_user_id: Optional[str] = None
    query: Optional[str] = None
    request_id: Optional[str] = None
    session_id: Optional[str] = None
