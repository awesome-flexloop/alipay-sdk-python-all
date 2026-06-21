#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserBillTaxDetail import UserBillTaxDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceBillTaxConfirmModel(AlipayModel):
    bill_end: Optional[str] = None
    bill_start: Optional[str] = None
    tenant_bill_no: Optional[str] = None
    user_bill_tax_details: Optional[List[UserBillTaxDetail]] = None
