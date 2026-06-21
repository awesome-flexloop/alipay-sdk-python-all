#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ArticlePicture import ArticlePicture
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArticleParagraph(AlipayModel):
    pictures: Optional[List[ArticlePicture]] = None
    text: Optional[str] = None
