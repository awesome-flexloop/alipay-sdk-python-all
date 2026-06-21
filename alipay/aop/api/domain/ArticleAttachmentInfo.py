#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArticleAttachmentInfo(AlipayModel):
    file_name: Optional[str] = None
    id: Optional[str] = None
    key: Optional[str] = None
    url: Optional[str] = None
