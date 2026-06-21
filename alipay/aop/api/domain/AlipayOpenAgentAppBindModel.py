#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAgentAppBindModel(AlipayModel):
    agent_id: Optional[str] = None
    app_agentcode: Optional[str] = None
