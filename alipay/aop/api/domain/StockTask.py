#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StockTask(AlipayModel):
    ad_user_id: Optional[str] = None
    query_time: Optional[str] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
