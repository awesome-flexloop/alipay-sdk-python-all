#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CheckInUnusualNotifyDetail(AlipayModel):
    checked_total: Optional[str] = None
    gmt_push: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    total: Optional[str] = None
    unchecked_total: Optional[str] = None
