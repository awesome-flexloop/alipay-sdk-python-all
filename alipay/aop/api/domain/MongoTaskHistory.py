#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MongoTaskHistory(AlipayModel):
    process: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
    task_type: Optional[str] = None
