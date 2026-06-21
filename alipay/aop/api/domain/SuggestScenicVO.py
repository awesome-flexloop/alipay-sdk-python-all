#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SuggestScenicVO(AlipayModel):
    suggest_pic_url: Optional[str] = None
    suggest_rating: Optional[str] = None
    suggest_time: Optional[str] = None
    suggest_title: Optional[str] = None
