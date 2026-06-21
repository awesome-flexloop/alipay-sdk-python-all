#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecommendQuestion(AlipayModel):
    click_action: Optional[str] = None
    recommend_query: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
