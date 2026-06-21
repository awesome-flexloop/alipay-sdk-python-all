#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LiveSubTaskList(AlipayModel):
    sub_task_status: Optional[str] = None
    sub_task_type: Optional[str] = None
