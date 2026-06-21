#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceSubTaskCreateOpenapiResult(AlipayModel):
    sub_task_id: Optional[str] = None
    sub_task_type: Optional[str] = None
    task_index: Optional[str] = None
