#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ArMonthlyBillDTO import ArMonthlyBillDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInvoicereceiptCreateModel(AlipayModel):
    event_code: Optional[str] = None
    event_type: Optional[str] = None
    monthly_bill: Optional[ArMonthlyBillDTO] = None
    msg_id: Optional[str] = None
    out_biz_type: Optional[str] = None
