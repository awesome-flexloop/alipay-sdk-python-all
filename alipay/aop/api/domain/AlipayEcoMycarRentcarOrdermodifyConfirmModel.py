#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarOrdermodifyConfirmModel(AlipayModel):
    confirm_result: Optional[str] = None
    modified_out_order_no: Optional[str] = None
    open_id: Optional[str] = None
    parent_out_order_no: Optional[str] = None
    reject_reason: Optional[str] = None
    user_id: Optional[str] = None
