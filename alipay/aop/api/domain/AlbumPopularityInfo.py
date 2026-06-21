#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlbumPopularityInfo(AlipayModel):
    buy_count: Optional[str] = None
    collect_count: Optional[str] = None
    play_count: Optional[str] = None
    score: Optional[str] = None
    share_count: Optional[str] = None
