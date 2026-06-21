#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubTaskInfo(AlipayModel):
    execute_result: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    type_desc: Optional[str] = None
