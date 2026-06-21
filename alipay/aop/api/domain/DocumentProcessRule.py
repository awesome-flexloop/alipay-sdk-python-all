#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChunkConfig import ChunkConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DocumentProcessRule(AlipayModel):
    chunk_config: Optional[ChunkConfig] = None
    chunk_digest: Optional[str] = None
    similar_question: Optional[str] = None
