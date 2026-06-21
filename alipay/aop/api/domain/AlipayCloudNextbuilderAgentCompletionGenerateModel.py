#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudNextbuilderAgentCompletionGenerateModel(AlipayModel):
    agent_id: Optional[str] = None
    config_version: Optional[str] = None
    inputs: Optional[str] = None
    latitude: Optional[str] = None
    llm_thinking: Optional[str] = None
    longitude: Optional[str] = None
    outer_user_id: Optional[str] = None
    request_id: Optional[str] = None
    session_id: Optional[str] = None
