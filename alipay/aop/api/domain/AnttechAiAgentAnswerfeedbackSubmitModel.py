#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiAgentAnswerfeedbackSubmitModel(AlipayModel):
    feedback: Optional[str] = None
    msg_id: Optional[str] = None
    scene_user_id: Optional[str] = None
    session_id: Optional[str] = None
