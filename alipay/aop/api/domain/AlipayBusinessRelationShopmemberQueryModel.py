#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessRelationShopmemberQueryModel(AlipayModel):
    mall_pid: Optional[str] = None
    real_shop_no: Optional[str] = None
