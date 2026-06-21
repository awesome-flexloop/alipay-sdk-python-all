#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssistantActivityVO import AssistantActivityVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityAssistantMsgContentVO(AlipayModel):
    activity_list: Optional[List[AssistantActivityVO]] = None
    recommend_text: Optional[str] = None
