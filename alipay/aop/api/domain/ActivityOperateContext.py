#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityGoodsBenefit import ActivityGoodsBenefit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityOperateContext(AlipayModel):
    activity_goods_benefit: Optional[ActivityGoodsBenefit] = None
    activity_status: Optional[str] = None
