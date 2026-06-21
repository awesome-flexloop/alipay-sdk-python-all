#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RankHotDataResult(AlipayModel):
    hot_id: Optional[str] = None
    index: Optional[str] = None
    label: Optional[str] = None
    publish_time: Optional[str] = None
    rank: Optional[str] = None
    series_id: Optional[str] = None
    title: Optional[str] = None
    unique_id: Optional[str] = None
