#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudNextbuilderAgentConversationQueryModel(AlipayModel):
    agent_id: Optional[str] = None
    from_source: Optional[str] = None
    from_time: Optional[str] = None
    outer_user_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    to_time: Optional[str] = None
