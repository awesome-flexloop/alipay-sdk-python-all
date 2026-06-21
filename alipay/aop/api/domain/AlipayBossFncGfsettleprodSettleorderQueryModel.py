#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApSettleOrderQueryOrder import ApSettleOrderQueryOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodSettleorderQueryModel(AlipayModel):
    ap_settle_order_query_order: Optional[ApSettleOrderQueryOrder] = None
