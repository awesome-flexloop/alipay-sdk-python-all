#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenContentGoodsCheckResult import OpenContentGoodsCheckResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LiveStoreItemInfoDTO(AlipayModel):
    check_result: Optional[OpenContentGoodsCheckResult] = None
    in_store: Optional[str] = None
    item_id: Optional[str] = None
