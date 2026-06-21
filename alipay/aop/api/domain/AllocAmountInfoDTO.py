#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentRoyaltyDetailDTO import RentRoyaltyDetailDTO
from alipay.aop.api.domain.RoyaltyDTO import RoyaltyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AllocAmountInfoDTO(AlipayModel):
    buy_out_royalty: Optional[RoyaltyDTO] = None
    invest_app_id: Optional[str] = None
    invest_id: Optional[str] = None
    rent_royalty_details: Optional[List[RentRoyaltyDetailDTO]] = None
