#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskBaseInfo(AlipayModel):
    gmt_begin: Optional[str] = None
    gmt_end: Optional[str] = None
    sign_up_begin_time: Optional[str] = None
    sign_up_end_time: Optional[str] = None
    task_name: Optional[str] = None
    task_type: Optional[str] = None
