#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommodityExtInfoConfirm import CommodityExtInfoConfirm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketCommodityExtendinfosConfirmModel(AlipayModel):
    commodity_ext_infos: Optional[List[CommodityExtInfoConfirm]] = None
    commodity_id: Optional[str] = None
    memo: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
