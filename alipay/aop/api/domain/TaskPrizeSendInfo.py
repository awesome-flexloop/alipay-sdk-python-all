#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PrizeSendInfo import PrizeSendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskPrizeSendInfo(AlipayModel):
    prize_send_list: Optional[List[PrizeSendInfo]] = None
    task_id: Optional[str] = None
