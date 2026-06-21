#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallItemDtos import MallItemDtos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallMergeCartRequestDto(AlipayModel):
    app_code: Optional[str] = None
    fix_user_id: Optional[str] = None
    items: Optional[List[MallItemDtos]] = None
    order_id: Optional[str] = None
