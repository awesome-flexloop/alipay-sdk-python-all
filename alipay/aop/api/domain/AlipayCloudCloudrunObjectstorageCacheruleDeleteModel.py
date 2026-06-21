#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageCacheruleDeleteModel(AlipayModel):
    assume_token: Optional[str] = None
    cache_key: Optional[str] = None
    cache_type: Optional[str] = None
    env: Optional[str] = None
