#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudNextbuilderAgentMessageQueryModel(AlipayModel):
    agent_id: Optional[str] = None
    conversation_id: Optional[str] = None
    from_source: Optional[str] = None
    order: Optional[str] = None
    order_by: Optional[str] = None
    outer_user_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
