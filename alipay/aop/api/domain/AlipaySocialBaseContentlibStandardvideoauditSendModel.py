#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseContentlibStandardvideoauditSendModel(AlipayModel):
    action_type: Optional[str] = None
    ext_info: Optional[str] = None
    reason: Optional[str] = None
    source_publish_date: Optional[str] = None
    video_id: Optional[str] = None
    video_length: Optional[str] = None
    video_publish_type: Optional[str] = None
    video_size: Optional[str] = None
    video_tags: Optional[str] = None
    video_url: Optional[str] = None
