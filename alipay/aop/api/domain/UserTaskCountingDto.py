#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserTaskCountingDto(AlipayModel):
    cycle_acc_count: Optional[str] = None
    total_consecutive_count: Optional[str] = None
