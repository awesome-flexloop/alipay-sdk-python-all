#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ArticleAttachmentInfo import ArticleAttachmentInfo
from alipay.aop.api.domain.BaseArticleInfo import BaseArticleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmSwArticleCreateModel(AlipayModel):
    attachments: Optional[List[ArticleAttachmentInfo]] = None
    category_id: Optional[str] = None
    ccs_instance_id: Optional[str] = None
    content: Optional[str] = None
    extend_titles: Optional[str] = None
    keywords: Optional[str] = None
    library_id: Optional[str] = None
    publish_end: Optional[str] = None
    publish_start: Optional[str] = None
    related_articles: Optional[List[BaseArticleInfo]] = None
    scene_codes: Optional[str] = None
    title: Optional[str] = None
