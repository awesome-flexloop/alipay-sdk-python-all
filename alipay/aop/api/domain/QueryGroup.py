#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QueryComplexLabelRule import QueryComplexLabelRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryGroup(AlipayModel):
    count: Optional[str] = None
    id: Optional[str] = None
    label_rule: Optional[List[QueryComplexLabelRule]] = None
    name: Optional[str] = None
