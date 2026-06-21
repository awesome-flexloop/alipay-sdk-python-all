#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoKnowledgeDocumentBindModel(AlipayModel):
    api_key: Optional[str] = None
    customer_id: Optional[str] = None
    document_id: Optional[str] = None
    index_columns: Optional[str] = None
    knowledge_base_id: Optional[str] = None
    operator: Optional[str] = None
    tenant_id: Optional[str] = None
