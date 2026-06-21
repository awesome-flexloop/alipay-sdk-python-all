#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecommendInfo(AlipayModel):
    jump_url: Optional[str] = None
    recommend_content: Optional[str] = None
    recommend_img: Optional[str] = None
    recommend_type: Optional[str] = None
