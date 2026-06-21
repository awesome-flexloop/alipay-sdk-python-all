#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityQueryResult(AlipayModel):
    biz_code: Optional[str] = None
    biz_msg: Optional[str] = None
    query_app_id: Optional[str] = None
