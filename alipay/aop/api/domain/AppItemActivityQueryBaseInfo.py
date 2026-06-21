#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemActivityQueryBaseInfo(AlipayModel):
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_status: Optional[str] = None
