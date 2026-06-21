#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LiveSubTaskList import LiveSubTaskList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LiveTaskList(AlipayModel):
    date: Optional[str] = None
    date_formate: Optional[str] = None
    live_sub_task_list: Optional[List[LiveSubTaskList]] = None
    task_status: Optional[str] = None
    task_type: Optional[str] = None
