#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleDeductOutVO(AlipayModel):
    deduct_out: Optional[str] = None
    deduct_out_open_id: Optional[str] = None
    deduct_out_type: Optional[str] = None
    deduct_pid: Optional[str] = None
    deduct_pid_open_id: Optional[str] = None
