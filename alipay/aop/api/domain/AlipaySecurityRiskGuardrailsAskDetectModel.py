#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KeyValueMap import KeyValueMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskGuardrailsAskDetectModel(AlipayModel):
    business_properties: Optional[KeyValueMap] = None
    model_code: Optional[str] = None
    question: Optional[str] = None
    question_format: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
    service_name: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
