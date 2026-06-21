#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeRecommendArticles(AlipayModel):
    article_id: Optional[str] = None
    article_image: Optional[str] = None
    article_link: Optional[str] = None
    article_read_cnt: Optional[str] = None
    article_source: Optional[str] = None
    article_title: Optional[str] = None
