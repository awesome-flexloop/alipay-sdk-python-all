#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseContentlibNewsflashSendModel(AlipayModel):
    author: Optional[str] = None
    content: Optional[str] = None
    ext_info: Optional[str] = None
    images: Optional[str] = None
    opr_tags: Optional[str] = None
    publish_date: Optional[str] = None
    recommend: Optional[str] = None
    source_channel_key: Optional[str] = None
    source_id: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None
