#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TuitionQueryOrder import TuitionQueryOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTuitionSchoolpaymentBatchqueryModel(AlipayModel):
    isv_pid: Optional[str] = None
    pass_through_info: Optional[str] = None
    payment_orders: Optional[List[TuitionQueryOrder]] = None
