#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PointLogInfo(AlipayModel):
    point_log_amount: Optional[str] = None
    point_log_date: Optional[str] = None
    point_log_id: Optional[str] = None
    point_log_title: Optional[str] = None
