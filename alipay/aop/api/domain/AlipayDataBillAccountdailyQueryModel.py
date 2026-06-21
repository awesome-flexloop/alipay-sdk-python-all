#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillAccountdailyQueryModel(AlipayModel):
    agreement_no: Optional[str] = None
    agreement_product_code: Optional[str] = None
    bill_user_account_no: Optional[str] = None
    bill_user_id: Optional[str] = None
    date: Optional[str] = None
