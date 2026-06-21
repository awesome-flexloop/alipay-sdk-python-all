#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryInfo(AlipayModel):
    app_name: Optional[str] = None
    operator: Optional[str] = None
    query_type: Optional[str] = None
    user_no: Optional[str] = None
