#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVAgentInfoDTO(AlipayModel):
    agent_sub_name: Optional[str] = None
    pid: Optional[str] = None
    sub_pid: Optional[str] = None
