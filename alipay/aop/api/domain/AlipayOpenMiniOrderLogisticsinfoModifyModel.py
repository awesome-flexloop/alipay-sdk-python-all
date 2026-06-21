#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LogisticsOrderModifyDTO import LogisticsOrderModifyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderLogisticsinfoModifyModel(AlipayModel):
    logistics_list: Optional[List[LogisticsOrderModifyDTO]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    user_id: Optional[str] = None
