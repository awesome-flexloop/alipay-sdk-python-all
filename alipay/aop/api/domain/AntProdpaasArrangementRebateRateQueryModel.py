#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntProdpaasArrangementRebateRateQueryModel(AlipayModel):
    data_item_name: Optional[str] = None
    first_category_id: Optional[str] = None
    gmt_query: Optional[str] = None
