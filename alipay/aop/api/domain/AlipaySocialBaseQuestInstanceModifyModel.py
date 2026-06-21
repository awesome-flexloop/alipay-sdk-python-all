#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseQuestInstanceModifyModel(AlipayModel):
    quest_id: Optional[str] = None
    remind_time_range: Optional[str] = None
    source_id: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
