#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.QueryAIChatSessionConfigRequest import QueryAIChatSessionConfigRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAichatSessionCreateModel(AlipayModel):
    agent_custom_content: Optional[str] = None
    customer_id: Optional[str] = None
    query_config: Optional[QueryAIChatSessionConfigRequest] = None
    scene_id: Optional[str] = None
    session_id: Optional[str] = None
    source_id: Optional[str] = None
