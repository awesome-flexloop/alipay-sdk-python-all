#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgentAccountStates import AgentAccountStates
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ListAgentAccountStatesFacadeResponse(AlipayModel):
    current: Optional[str] = None
    list: Optional[List[AgentAccountStates]] = None
    page_size: Optional[str] = None
    total: Optional[str] = None
    total_page: Optional[str] = None
