#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccessGoodsDto import AccessGoodsDto
from alipay.aop.api.domain.AccessProductDto import AccessProductDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtCmallGoodsSyncModel(AlipayModel):
    access_goods_dto: Optional[AccessGoodsDto] = None
    access_product_dto: Optional[AccessProductDto] = None
