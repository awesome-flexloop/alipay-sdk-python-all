#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DataSecCheckResult(AlipayModel):
    check_date: Optional[str] = None
    data_id: Optional[str] = None
    data_status: Optional[str] = None
