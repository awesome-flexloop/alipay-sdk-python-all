#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityConsultInfo(AlipayModel):
    activity_id: Optional[str] = None
    error_code: Optional[str] = None
    success: Optional[str] = None
