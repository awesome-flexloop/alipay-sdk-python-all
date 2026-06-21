#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LegacyPreFilterDetail import LegacyPreFilterDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KnowledgeBaseSearchOption(AlipayModel):
    knowledge_base_id: Optional[str] = None
    legacy_pre_filters: Optional[List[LegacyPreFilterDetail]] = None
