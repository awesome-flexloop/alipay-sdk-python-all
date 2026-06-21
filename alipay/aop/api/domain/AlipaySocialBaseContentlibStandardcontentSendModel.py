#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseContentlibStandardcontentSendModel(AlipayModel):
    action_type: Optional[str] = None
    ext_info: Optional[str] = None
    public_id: Optional[str] = None
    source_author: Optional[str] = None
    source_category: Optional[str] = None
    source_content: Optional[str] = None
    source_cover: Optional[str] = None
    source_id: Optional[str] = None
    source_keywords: Optional[str] = None
    source_link: Optional[str] = None
    source_publish_date: Optional[str] = None
    source_summary: Optional[str] = None
    source_thumbnail_type: Optional[str] = None
    source_thumbnails: Optional[str] = None
    source_title: Optional[str] = None
