#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SchoolBatchQueryResult(AlipayModel):
    result_code: Optional[str] = None
    result_message: Optional[str] = None
    result_status: Optional[str] = None
