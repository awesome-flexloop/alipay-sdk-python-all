#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RpaCrawlerQueryCriteriaVO(AlipayModel):
    comparison: Optional[str] = None
    key: Optional[str] = None
    value: Optional[str] = None
    value_end: Optional[str] = None
    value_start: Optional[str] = None
    values: Optional[str] = None
