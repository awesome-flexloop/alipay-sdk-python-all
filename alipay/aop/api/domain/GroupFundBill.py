#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupFundDetail import GroupFundDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupFundBill(AlipayModel):
    actual_amount: Optional[str] = None
    amount: Optional[str] = None
    bill_no: Optional[str] = None
    bill_type: Optional[str] = None
    fund_details: Optional[List[GroupFundDetail]] = None
    status: Optional[str] = None
    transfer_no: Optional[str] = None
    user_id: Optional[str] = None
