#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ArticleAttachmentInfo import ArticleAttachmentInfo
from alipay.aop.api.domain.ArticleCategoryInfo import ArticleCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArticleInfo(AlipayModel):
    attachments: Optional[List[ArticleAttachmentInfo]] = None
    category_id: Optional[str] = None
    category_name_path: Optional[str] = None
    category_path: Optional[List[ArticleCategoryInfo]] = None
    content: Optional[str] = None
    create_time: Optional[str] = None
    creator_id: Optional[str] = None
    extend_titles: Optional[str] = None
    id: Optional[str] = None
    keywords: Optional[str] = None
    library_id: Optional[str] = None
    order_no: Optional[str] = None
    pictures: Optional[List[ArticleAttachmentInfo]] = None
    publish_end: Optional[str] = None
    publish_start: Optional[str] = None
    scene_codes: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    status_code: Optional[str] = None
    title: Optional[str] = None
    update_time: Optional[str] = None
    updater_id: Optional[str] = None
    updater_name: Optional[str] = None
