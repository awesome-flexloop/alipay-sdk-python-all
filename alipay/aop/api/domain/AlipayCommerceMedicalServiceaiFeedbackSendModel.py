#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalServiceaiFeedbackSendModel(AlipayModel):
    agent_id: Optional[str] = None
    answer: Optional[str] = None
    chat_id: Optional[str] = None
    feedback: Optional[str] = None
    open_id: Optional[str] = None
    out_user_id: Optional[str] = None
    out_user_type: Optional[str] = None
    query: Optional[str] = None
    rewrite: Optional[str] = None
    scene_code: Optional[str] = None
    session_id: Optional[str] = None
    trace_no: Optional[str] = None
