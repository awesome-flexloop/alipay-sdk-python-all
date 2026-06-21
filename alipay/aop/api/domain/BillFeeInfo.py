#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillFeeInfo(AlipayModel):
    commission_cash: Optional[str] = None
    commission_pid: Optional[str] = None
    commission_pid_name: Optional[str] = None
    commission_rate: Optional[str] = None
    commission_refund_cash: Optional[str] = None
    commission_refund_time: Optional[str] = None
    commission_time: Optional[str] = None
    commission_type: Optional[str] = None
