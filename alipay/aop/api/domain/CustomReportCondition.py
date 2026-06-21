#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DataTag import DataTag
from alipay.aop.api.domain.FilterTag import FilterTag
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomReportCondition(AlipayModel):
    condition_key: Optional[str] = None
    data_tags: Optional[List[DataTag]] = None
    filter_tags: Optional[List[FilterTag]] = None
    group_tags: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    sort_tags: Optional[str] = None
