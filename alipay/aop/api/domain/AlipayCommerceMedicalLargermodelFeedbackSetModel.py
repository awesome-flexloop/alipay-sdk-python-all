#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalLargermodelFeedbackSetModel(AlipayModel):
    chat_id: Optional[str] = None
    feedback: Optional[str] = None
    feedback_tags: Optional[str] = None
    open_id: Optional[str] = None
    out_user_id: Optional[str] = None
    outer_user_type: Optional[str] = None
    scene_code: Optional[str] = None
    session_id: Optional[str] = None
