#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SelectedBillInfo import SelectedBillInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppBillchargeOrderBatchcreateModel(AlipayModel):
    bill_list: Optional[List[SelectedBillInfo]] = None
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    source: Optional[str] = None
    total_pay_amount: Optional[str] = None
    user_id: Optional[str] = None
