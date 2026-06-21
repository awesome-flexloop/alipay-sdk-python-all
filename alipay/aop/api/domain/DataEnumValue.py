#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FilterTag import FilterTag
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DataEnumValue(AlipayModel):
    filter_tags: Optional[List[FilterTag]] = None
    label: Optional[str] = None
    value: Optional[str] = None
