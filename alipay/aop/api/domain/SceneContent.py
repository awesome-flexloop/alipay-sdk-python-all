#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneContent(AlipayModel):
    article_classify: Optional[str] = None
    author: Optional[str] = None
    content_id: Optional[str] = None
    cover: Optional[str] = None
    image_list: Optional[str] = None
    public_id: Optional[str] = None
    public_name: Optional[str] = None
    scheme: Optional[str] = None
    scm: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None
    total_praise_count: Optional[str] = None
    total_reply_count: Optional[str] = None
    total_view_count: Optional[str] = None
    type: Optional[str] = None
