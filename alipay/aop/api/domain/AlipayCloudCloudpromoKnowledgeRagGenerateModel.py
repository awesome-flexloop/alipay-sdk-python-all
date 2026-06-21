#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KnowledgeBaseSearchOption import KnowledgeBaseSearchOption
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoKnowledgeRagGenerateModel(AlipayModel):
    api_key: Optional[str] = None
    customer_id: Optional[str] = None
    options: Optional[List[KnowledgeBaseSearchOption]] = None
    query: Optional[str] = None
    similarity_threshold: Optional[str] = None
    tenant_id: Optional[str] = None
    top_k: Optional[str] = None
