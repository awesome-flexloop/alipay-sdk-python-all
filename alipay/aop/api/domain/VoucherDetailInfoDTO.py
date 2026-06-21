#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContributeDetailInfo import ContributeDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherDetailInfoDTO(AlipayModel):
    amount: Optional[str] = None
    id: Optional[str] = None
    memo: Optional[str] = None
    merchant_contribute: Optional[str] = None
    name: Optional[str] = None
    other_contribute: Optional[str] = None
    other_contribute_detail: Optional[List[ContributeDetailInfo]] = None
    purchase_ant_contribute: Optional[str] = None
    purchase_buyer_contribute: Optional[str] = None
    purchase_merchant_contribute: Optional[str] = None
    template_id: Optional[str] = None
    type: Optional[str] = None
