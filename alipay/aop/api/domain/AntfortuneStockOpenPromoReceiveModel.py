#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TargetSendOrderParam import TargetSendOrderParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockOpenPromoReceiveModel(AlipayModel):
    open_id: Optional[str] = None
    target_send_order_list: Optional[List[TargetSendOrderParam]] = None
    user_id: Optional[str] = None
