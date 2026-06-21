#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgentServiceInfo import AgentServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceGroup(AlipayModel):
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    position_code: Optional[str] = None
    service_list: Optional[List[AgentServiceInfo]] = None
