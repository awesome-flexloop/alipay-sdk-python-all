#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MallMergeCartRequestDto import MallMergeCartRequestDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtPunchoutBasketCreateModel(AlipayModel):
    param_mall_merge_cart_request_dto: Optional[MallMergeCartRequestDto] = None
