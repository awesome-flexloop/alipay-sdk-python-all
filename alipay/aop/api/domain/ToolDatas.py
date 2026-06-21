#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ToolDatas(AlipayModel):
    keyword: Optional[str] = None
    problem: Optional[str] = None
    solution: Optional[str] = None
    solution_type: Optional[str] = None
    task_id: Optional[str] = None
