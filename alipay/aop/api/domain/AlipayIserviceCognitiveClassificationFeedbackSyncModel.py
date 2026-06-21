#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCognitiveClassificationFeedbackSyncModel(AlipayModel):
    action_type: Optional[str] = None
    biz_code: Optional[str] = None
    cognition_content: Optional[str] = None
    cognition_type: Optional[str] = None
    feedback_category: Optional[str] = None
    feedback_rubbish: Optional[str] = None
    predict_category: Optional[str] = None
    predict_rubbish: Optional[str] = None
    trace_id: Optional[str] = None
