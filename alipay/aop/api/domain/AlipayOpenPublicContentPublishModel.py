#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicContentPublishModel(AlipayModel):
    action_url: Optional[str] = None
    article_id: Optional[str] = None
    content: Optional[str] = None
    cover_img: Optional[str] = None
    desc: Optional[str] = None
    end_time: Optional[str] = None
    source: Optional[str] = None
    title: Optional[str] = None
