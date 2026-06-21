#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JfExportInstBillModel(AlipayModel):
    amount: Optional[str] = None
    balance: Optional[str] = None
    bill_date: Optional[str] = None
    bill_fines: Optional[str] = None
    bill_key: Optional[str] = None
    extend_field: Optional[str] = None
    inst_bill_no: Optional[str] = None
    owner_name: Optional[str] = None
    uniq_id: Optional[str] = None
