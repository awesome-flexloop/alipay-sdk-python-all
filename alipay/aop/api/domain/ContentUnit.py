#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.StreamContent import StreamContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentUnit(AlipayModel):
    content: Optional[StreamContent] = None
    content_id: Optional[str] = None
    content_type: Optional[str] = None
    index_id: Optional[str] = None
