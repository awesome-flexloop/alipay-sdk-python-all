#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FaqModel import FaqModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedagentKnowledgeAppendModel(AlipayModel):
    agent_id: Optional[str] = None
    biz_type: Optional[str] = None
    id: Optional[str] = None
    metadata: Optional[str] = None
    open_id: Optional[str] = None
    operation_type: Optional[str] = None
    qa: Optional[FaqModel] = None
    tags: Optional[str] = None
    text_content: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
