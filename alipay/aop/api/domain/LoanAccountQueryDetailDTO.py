#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanAccountQueryDetailDTO(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    inst_id: Optional[str] = None
    inst_in_time: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    principal_user_id: Optional[str] = None
    remain_amount: Optional[str] = None
