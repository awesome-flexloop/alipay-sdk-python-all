#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApSettleOrderQueryOrder(AlipayModel):
    apply_id: Optional[str] = None
    bill_no: Optional[str] = None
    end_date: Optional[str] = None
    inst_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
