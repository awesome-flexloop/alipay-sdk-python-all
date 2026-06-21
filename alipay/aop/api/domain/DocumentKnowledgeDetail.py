#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RelatedDocumentFragments import RelatedDocumentFragments
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DocumentKnowledgeDetail(AlipayModel):
    document_answer: Optional[str] = None
    related_document_fragments: Optional[List[RelatedDocumentFragments]] = None
    stream_output: Optional[str] = None
