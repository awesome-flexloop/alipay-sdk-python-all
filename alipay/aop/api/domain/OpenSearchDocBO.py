#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SearchDocAbstractBO import SearchDocAbstractBO
from alipay.aop.api.domain.SearchScoreInfoBO import SearchScoreInfoBO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenSearchDocBO(AlipayModel):
    abstract_extract: Optional[str] = None
    channel: Optional[str] = None
    chunk: Optional[str] = None
    doc: Optional[str] = None
    doc_abstract: Optional[str] = None
    doc_id: Optional[str] = None
    doc_url: Optional[str] = None
    model_abstract_score: Optional[str] = None
    pic_afts_url_list: Optional[str] = None
    pic_oss_path: Optional[str] = None
    publish_timestamp: Optional[str] = None
    rel_score: Optional[str] = None
    scale_score: Optional[str] = None
    search_doc_abstract: Optional[SearchDocAbstractBO] = None
    search_score_info: Optional[SearchScoreInfoBO] = None
    source: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
