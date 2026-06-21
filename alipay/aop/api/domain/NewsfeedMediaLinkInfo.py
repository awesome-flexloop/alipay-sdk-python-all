#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsfeedMediaLinkInfo(AlipayModel):
    content_id: Optional[str] = None
    content_source: Optional[str] = None
    content_type: Optional[str] = None
    desc: Optional[str] = None
    thumb: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
