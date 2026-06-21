#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentChatInfo(AlipayModel):
    ccs_instance_id: Optional[str] = None
    extended_group_ids: Optional[str] = None
    group_id: Optional[str] = None
    level_id: Optional[str] = None
