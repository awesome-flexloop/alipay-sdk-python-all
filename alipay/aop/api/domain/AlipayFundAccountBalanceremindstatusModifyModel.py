#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAccountBalanceremindstatusModifyModel(AlipayModel):
    biz_scene: Optional[str] = None
    plan_id: Optional[str] = None
    plan_version: Optional[str] = None
    product_code: Optional[str] = None
    status: Optional[str] = None
