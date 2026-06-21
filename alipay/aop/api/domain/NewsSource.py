#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KeywordsHighlight import KeywordsHighlight
from alipay.aop.api.domain.NewsConcerned import NewsConcerned
from alipay.aop.api.domain.NewsNerEntity import NewsNerEntity
from alipay.aop.api.domain.NewsRelatedCompany import NewsRelatedCompany
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsSource(AlipayModel):
    author_name: Optional[str] = None
    concerned: Optional[List[NewsConcerned]] = None
    content_url: Optional[str] = None
    doc_self_content_sign: Optional[str] = None
    first_publish_media: Optional[str] = None
    highlight: Optional[KeywordsHighlight] = None
    images: Optional[str] = None
    media_source: Optional[str] = None
    ner_entities: Optional[List[NewsNerEntity]] = None
    obj_id: Optional[str] = None
    pub_time: Optional[str] = None
    related_companies: Optional[List[NewsRelatedCompany]] = None
    searchable_text: Optional[str] = None
    source_doc_id: Optional[str] = None
    source_doc_type: Optional[str] = None
    source_type: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None
