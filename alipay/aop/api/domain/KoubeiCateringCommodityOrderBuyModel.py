#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringCommodityOrderBuyModel(AlipayModel):
    agent_id: Optional[str] = None
    agent_type: Optional[str] = None
    consumer_card_no: Optional[str] = None
    merchandise_id: Optional[str] = None
    shop_ids: Optional[str] = None
