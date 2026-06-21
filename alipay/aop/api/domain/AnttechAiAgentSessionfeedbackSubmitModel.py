#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiAgentSessionfeedbackSubmitModel(AlipayModel):
    feedback: Optional[str] = None
    satisfaction: Optional[str] = None
    scene_user_id: Optional[str] = None
    session_id: Optional[str] = None
