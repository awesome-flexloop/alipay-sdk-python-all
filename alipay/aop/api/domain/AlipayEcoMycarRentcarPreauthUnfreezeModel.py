#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarPreauthUnfreezeModel(AlipayModel):
    fund_type: Optional[str] = None
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    unfreeze_amount: Optional[str] = None
    user_id: Optional[str] = None
