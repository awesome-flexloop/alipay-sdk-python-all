#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AIStreamContent(AlipayModel):
    content_type: Optional[str] = None
    has_next: Optional[str] = None
    index: Optional[str] = None
    inner_biz_content: Optional[str] = None
    item_id: Optional[str] = None
    text: Optional[str] = None
