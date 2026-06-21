#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArticleCategoryInfo(AlipayModel):
    children: Optional[str] = None
    description: Optional[str] = None
    father_id: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    tags: Optional[str] = None
