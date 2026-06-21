#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Article import Article
from alipay.aop.api.domain.TextContent import TextContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PublicMessageBody(AlipayModel):
    articles: Optional[List[Article]] = None
    msg_type: Optional[str] = None
    text: Optional[TextContent] = None
