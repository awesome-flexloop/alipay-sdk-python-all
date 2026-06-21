#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppBillkeyUpgradeModel(AlipayModel):
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    new_bill_key: Optional[str] = None
    operation_type: Optional[str] = None
    sub_biz_type: Optional[str] = None
