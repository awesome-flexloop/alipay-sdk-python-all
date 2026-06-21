#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RedisInstanceInfo(AlipayModel):
    instance_id: Optional[str] = None
    instance_name: Optional[str] = None
