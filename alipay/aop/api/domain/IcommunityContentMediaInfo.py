#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcommunityContentMediaInfo(AlipayModel):
    cover_img_src: Optional[str] = None
    media_content_height: Optional[str] = None
    media_content_width: Optional[str] = None
    media_src: Optional[str] = None
    media_type: Optional[str] = None
