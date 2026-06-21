#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardInstanceDO import CardInstanceDO
from alipay.aop.api.domain.CardPromoDO import CardPromoDO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuestInstanceDO(AlipayModel):
    action_schema: Optional[str] = None
    card_instance: Optional[CardInstanceDO] = None
    card_promos: Optional[List[CardPromoDO]] = None
    day_count: Optional[str] = None
    icon: Optional[str] = None
    instance_id: Optional[str] = None
    join_count: Optional[str] = None
    joined: Optional[str] = None
    marked: Optional[str] = None
    quest_id: Optional[str] = None
    remind_times: Optional[str] = None
    title: Optional[str] = None
