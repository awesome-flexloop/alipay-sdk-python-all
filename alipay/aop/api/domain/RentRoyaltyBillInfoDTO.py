#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentRoyaltyBillDetailDTO import RentRoyaltyBillDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRoyaltyBillInfoDTO(AlipayModel):
    biz_order_id: Optional[str] = None
    invest_name: Optional[str] = None
    invest_pid: Optional[str] = None
    out_order_id: Optional[str] = None
    royalty_detail_list: Optional[List[RentRoyaltyBillDetailDTO]] = None
    seller_id: Optional[str] = None
    seller_name: Optional[str] = None
