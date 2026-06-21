#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AllocDetailDTO(AlipayModel):
    account_id: Optional[str] = None
    alloc_amount: Optional[str] = None
    alloc_error_code: Optional[str] = None
    alloc_error_msg: Optional[str] = None
    alloc_status: Optional[str] = None
    alloc_time: Optional[str] = None
    detail_id: Optional[str] = None
    fund_plan_id: Optional[str] = None
