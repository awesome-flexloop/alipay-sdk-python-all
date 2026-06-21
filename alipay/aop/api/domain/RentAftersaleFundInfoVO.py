#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentAftersaleFundItemVO import RentAftersaleFundItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentAftersaleFundInfoVO(AlipayModel):
    fund_item_list: Optional[List[RentAftersaleFundItemVO]] = None
    total_amount: Optional[str] = None
