#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseProcessInstanceAssignModel(AlipayModel):
    assignee: Optional[str] = None
    assignee_work_no: Optional[str] = None
    memo: Optional[str] = None
    node: Optional[str] = None
    operator_id: Optional[str] = None
    pu_id: Optional[str] = None
    task_operator_id: Optional[str] = None
