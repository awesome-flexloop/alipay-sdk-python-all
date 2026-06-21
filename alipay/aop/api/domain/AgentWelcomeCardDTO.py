#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentWelcomeCardDTO(AlipayModel):
    agent_name: Optional[str] = None
    card_icon: Optional[str] = None
    card_slogan: Optional[str] = None
    intro_desc: Optional[str] = None
    intro_title: Optional[str] = None
    pre_question: Optional[str] = None
