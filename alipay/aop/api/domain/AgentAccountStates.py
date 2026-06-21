#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentAccountStates(AlipayModel):
    agent_id: Optional[str] = None
    agent_name: Optional[str] = None
    dn: Optional[str] = None
    instance_id: Optional[str] = None
    login_name: Optional[str] = None
    state: Optional[str] = None
    state_duration: Optional[str] = None
