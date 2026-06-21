#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MediaContentList(AlipayModel):
    biz_type: Optional[str] = None
    content: Optional[str] = None
    media_type: Optional[str] = None
