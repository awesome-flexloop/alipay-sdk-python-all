#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RankSaleTrendResult(AlipayModel):
    city_name: Optional[str] = None
    end_date: Optional[str] = None
    last_rank_value: Optional[str] = None
    month: Optional[str] = None
    rank: Optional[str] = None
    rank_value: Optional[str] = None
    start_date: Optional[str] = None
