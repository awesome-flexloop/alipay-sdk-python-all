#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditBillrepayQueryModel(AlipayModel):
    end_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    loan_out_biz_no: Optional[str] = None
    start_date: Optional[str] = None
