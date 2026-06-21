#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsEnrollInfo(AlipayModel):
    enroll_id: Optional[str] = None
    remain_stock: Optional[str] = None
    status: Optional[str] = None
    status_reason: Optional[str] = None
    target_id: Optional[str] = None
    total_stock: Optional[str] = None
    update_time: Optional[str] = None
