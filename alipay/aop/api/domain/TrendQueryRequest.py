#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrendQueryRequest(AlipayModel):
    dim: Optional[str] = None
    end_date: Optional[str] = None
    exclude_import: Optional[str] = None
    relation_type: Optional[str] = None
    start_date: Optional[str] = None
    user_key: Optional[str] = None
