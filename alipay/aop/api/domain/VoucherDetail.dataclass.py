#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional
from typing import List

from alipay.aop.api.domain.ContributeDetail import ContributeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherDetail(AlipayModel):
    amount: Optional[str] = None
    id: Optional[str] = None
    memo: Optional[str] = None
    merchant_contribute: Optional[str] = None
    name: Optional[str] = None
    other_contribute: Optional[str] = None
    other_contribute_detail: Optional[List[ContributeDetail]] = None
    purchase_ant_contribute: Optional[str] = None
    purchase_buyer_contribute: Optional[str] = None
    purchase_merchant_contribute: Optional[str] = None
    template_id: Optional[str] = None
    type: Optional[str] = None
