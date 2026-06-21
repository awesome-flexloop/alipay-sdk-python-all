#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayUserVO import CreditPayUserVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandQuotaQueryCondition(AlipayModel):
    is_query_seller_list: Optional[str] = None
    seller_info: Optional[CreditPayUserVO] = None
