#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuQueryParam import SkuQueryParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMallSkustatusQueryModel(AlipayModel):
    division_code: Optional[str] = None
    purchaser_id: Optional[str] = None
    sku_query_params: Optional[List[SkuQueryParam]] = None
