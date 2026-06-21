#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopCommentInfo(AlipayModel):
    avg_popularity: Optional[str] = None
    avg_popularity_name: Optional[str] = None
    score: Optional[str] = None
    star: Optional[str] = None
