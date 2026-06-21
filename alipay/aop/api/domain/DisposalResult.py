#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DisposalResult(AlipayModel):
    end_time: Optional[str] = None
    entity_id: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    strategy_code: Optional[str] = None
    task_code: Optional[str] = None
