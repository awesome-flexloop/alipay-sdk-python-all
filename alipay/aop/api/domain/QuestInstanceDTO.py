#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuestInstanceDTO(AlipayModel):
    action_schema: Optional[str] = None
    day_count: Optional[str] = None
    icon: Optional[str] = None
    instance_id: Optional[str] = None
    join_count: Optional[str] = None
    joined: Optional[str] = None
    marked: Optional[str] = None
    quest_id: Optional[str] = None
    title: Optional[str] = None
