#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityDetail(AlipayModel):
    activity_id: Optional[str] = None
    activity_type: Optional[str] = None
    voucher_constraint: Optional[str] = None
    voucher_desc: Optional[str] = None
    voucher_interest: Optional[str] = None
    voucher_type: Optional[str] = None
