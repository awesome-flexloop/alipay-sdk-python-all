#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TaskQuery import TaskQuery
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseAnttaskTasksQueryModel(AlipayModel):
    auth_key: Optional[str] = None
    date_time: Optional[str] = None
    query: Optional[TaskQuery] = None
    signature: Optional[str] = None
