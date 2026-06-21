#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsAggregationValue(AlipayModel):
    doc_count: Optional[str] = None
    key: Optional[str] = None
