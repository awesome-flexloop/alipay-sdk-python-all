#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnswerKnowledgeDetail(AlipayModel):
    knowledge_content: Optional[str] = None
    knowledge_id: Optional[str] = None
    knowledge_title: Optional[str] = None
    knowledge_type: Optional[str] = None
