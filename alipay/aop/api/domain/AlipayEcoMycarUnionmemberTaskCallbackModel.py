#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarUnionmemberTaskCallbackModel(AlipayModel):
    action_type: Optional[str] = None
    manufacturer_id: Optional[str] = None
    occur_time: Optional[str] = None
    open_id: Optional[str] = None
    task_type: Optional[str] = None
    user_id: Optional[str] = None
