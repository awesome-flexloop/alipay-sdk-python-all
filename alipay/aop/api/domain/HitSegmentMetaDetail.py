#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HitSegmentMetaDetail(AlipayModel):
    document_id: Optional[str] = None
    document_name: Optional[str] = None
    knowledge_base_id: Optional[str] = None
    segment_id: Optional[str] = None
    segment_position: Optional[str] = None
