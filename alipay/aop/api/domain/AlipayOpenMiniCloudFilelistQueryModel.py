#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniCloudFilelistQueryModel(AlipayModel):
    cloud_id: Optional[str] = None
    next_token: Optional[str] = None
    page_size: Optional[str] = None
    path: Optional[str] = None
    prefix: Optional[str] = None
