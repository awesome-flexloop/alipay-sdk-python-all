#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RobbyOpenTaskCancelModel(AlipayModel):
    sn: Optional[str] = None
    sub_biz_no: Optional[str] = None
    task_no: Optional[str] = None
