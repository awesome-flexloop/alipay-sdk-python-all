#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BehaviorQueryRequest(AlipayModel):
    feature: Optional[str] = None
    object_id: Optional[str] = None
    object_type: Optional[str] = None
    relation_type: Optional[str] = None
    report_date: Optional[str] = None
