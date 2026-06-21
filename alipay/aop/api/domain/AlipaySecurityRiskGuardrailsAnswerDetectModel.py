#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KeyValueMap import KeyValueMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskGuardrailsAnswerDetectModel(AlipayModel):
    answer: Optional[str] = None
    answer_flow_id: Optional[str] = None
    answer_format: Optional[str] = None
    answer_index: Optional[str] = None
    answer_type: Optional[str] = None
    business_properties: Optional[KeyValueMap] = None
    model_code: Optional[str] = None
    question: Optional[str] = None
    question_format: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
    service_name: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
