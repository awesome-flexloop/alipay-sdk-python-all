#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryComplexLabelRule(AlipayModel):
    label_id: Optional[str] = None
    label_name: Optional[str] = None
    label_value: Optional[str] = None
    operator: Optional[str] = None
