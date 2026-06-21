#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupGiftVO import GroupGiftVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantGroupGroupgiftCreateModel(AlipayModel):
    group_gifts: Optional[List[GroupGiftVO]] = None
    group_ids: Optional[str] = None
