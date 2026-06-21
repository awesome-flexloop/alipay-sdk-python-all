#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageCacheruleRefreshModel(AlipayModel):
    assume_token: Optional[str] = None
    data: Optional[str] = None
    env: Optional[str] = None
    id_app: Optional[str] = None
    type: Optional[str] = None
