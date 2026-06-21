#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttachmentDetailInfo import AttachmentDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KnowledgeDetail(AlipayModel):
    attachments: Optional[List[AttachmentDetailInfo]] = None
    content: Optional[str] = None
    knowledge_id: Optional[str] = None
    library_id: Optional[str] = None
    title: Optional[str] = None
