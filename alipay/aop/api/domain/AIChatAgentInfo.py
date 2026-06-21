#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AIChatAgentInfo(AlipayModel):
    agent_id: Optional[str] = None
    name: Optional[str] = None
    owner_id: Optional[str] = None
    scene_type: Optional[str] = None
