#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AsyncConfigDestination(AlipayModel):
    destination_type: Optional[str] = None
    function_name: Optional[str] = None
