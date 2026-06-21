#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperationList(AlipayModel):
    task_id: Optional[str] = None
    task_progress: Optional[str] = None
    task_start_time: Optional[str] = None
    task_status: Optional[str] = None
    task_type: Optional[str] = None
