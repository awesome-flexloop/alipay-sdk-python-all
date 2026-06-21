#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskTemplateOperationLogDTO(AlipayModel):
    action_time: Optional[str] = None
    action_type: Optional[str] = None
    operator: Optional[str] = None
    task_template_id: Optional[str] = None
