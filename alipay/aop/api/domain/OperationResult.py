#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperationResult(AlipayModel):
    failure_count: Optional[str] = None
    failure_ids: Optional[str] = None
    success_count: Optional[str] = None
    success_ids: Optional[str] = None
