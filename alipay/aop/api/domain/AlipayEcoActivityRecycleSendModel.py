#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnergyGoodRequest import EnergyGoodRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoActivityRecycleSendModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    energy_appid: Optional[str] = None
    item_list: Optional[List[EnergyGoodRequest]] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    seller_id: Optional[str] = None
    seller_open_id: Optional[str] = None
