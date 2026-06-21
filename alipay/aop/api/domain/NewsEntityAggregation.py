#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NewsAggregationValue import NewsAggregationValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsEntityAggregation(AlipayModel):
    cows: Optional[List[NewsAggregationValue]] = None
    ogws: Optional[List[NewsAggregationValue]] = None
    ppws: Optional[List[NewsAggregationValue]] = None
