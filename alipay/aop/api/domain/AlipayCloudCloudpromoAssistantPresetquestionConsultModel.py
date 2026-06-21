#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAssistantPresetquestionConsultModel(AlipayModel):
    ask_time: Optional[str] = None
    customer_id: Optional[str] = None
    question_content: Optional[str] = None
    question_id: Optional[str] = None
    scene_type: Optional[str] = None
    session_id: Optional[str] = None
    source_id: Optional[str] = None
