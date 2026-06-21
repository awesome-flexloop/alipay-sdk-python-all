#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AsyncConfigDestination import AsyncConfigDestination
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FunctionAsyncConfig(AlipayModel):
    on_failure: Optional[AsyncConfigDestination] = None
    on_success: Optional[AsyncConfigDestination] = None
