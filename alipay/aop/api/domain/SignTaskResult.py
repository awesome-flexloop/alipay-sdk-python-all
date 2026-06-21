#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignTaskResult(AlipayModel):
    biz_id: Optional[str] = None
    sign_enter_url: Optional[str] = None
    task_id: Optional[str] = None
