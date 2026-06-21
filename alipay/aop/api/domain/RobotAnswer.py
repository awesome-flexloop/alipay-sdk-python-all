#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DocumentKnowledgeDetail import DocumentKnowledgeDetail
from alipay.aop.api.domain.DstDetail import DstDetail
from alipay.aop.api.domain.KnowledgeDetail import KnowledgeDetail
from alipay.aop.api.domain.RecommendDetail import RecommendDetail
from alipay.aop.api.domain.TextDetail import TextDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RobotAnswer(AlipayModel):
    document_knowledge: Optional[DocumentKnowledgeDetail] = None
    dst: Optional[DstDetail] = None
    knowledge: Optional[KnowledgeDetail] = None
    recommends: Optional[List[RecommendDetail]] = None
    text: Optional[TextDetail] = None
