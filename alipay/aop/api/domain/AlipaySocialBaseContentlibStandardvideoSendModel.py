#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseContentlibStandardvideoSendModel(AlipayModel):
    action_type: Optional[str] = None
    ext_info: Optional[str] = None
    public_id: Optional[str] = None
    source_author: Optional[str] = None
    source_category: Optional[str] = None
    source_cover: Optional[str] = None
    source_id: Optional[str] = None
    source_publish_date: Optional[str] = None
    source_summary: Optional[str] = None
    source_title: Optional[str] = None
    video_id: Optional[str] = None
    video_length: Optional[str] = None
    video_publish_type: Optional[str] = None
    video_size: Optional[str] = None
    video_tags: Optional[str] = None
    video_url: Optional[str] = None
