#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserTaskProgress(AlipayModel):
    progress_time: Optional[str] = None
    use_discount_amount: Optional[str] = None
    use_status: Optional[str] = None
