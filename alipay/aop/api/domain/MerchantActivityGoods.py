#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityGoods import ActivityGoods
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantActivityGoods(AlipayModel):
    activity_goods_benefit: Optional[List[ActivityGoods]] = None
    merchant_activity_status: Optional[str] = None
    merchant_id: Optional[str] = None
