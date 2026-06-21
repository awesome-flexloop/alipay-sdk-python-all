#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageCacheruleAddModel(AlipayModel):
    assume_token: Optional[str] = None
    cache_key: Optional[str] = None
    cache_priority: Optional[str] = None
    cache_timeout: Optional[str] = None
    cache_type: Optional[str] = None
    env: Optional[str] = None
