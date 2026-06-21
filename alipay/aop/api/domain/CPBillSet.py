#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CPBillSet(AlipayModel):
    acct_period: Optional[str] = None
    bill_entry_amount: Optional[str] = None
    bill_entry_id: Optional[str] = None
    cost_type: Optional[str] = None
    deadline: Optional[str] = None
    out_room_id: Optional[str] = None
    relate_id: Optional[str] = None
    release_day: Optional[str] = None
    remark_str: Optional[str] = None
    room_address: Optional[str] = None
