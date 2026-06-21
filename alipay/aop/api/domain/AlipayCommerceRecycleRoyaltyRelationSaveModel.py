#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleRoyaltyRelationVO import RecycleRoyaltyRelationVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleRoyaltyRelationSaveModel(AlipayModel):
    handle_type: Optional[str] = None
    relation_list: Optional[List[RecycleRoyaltyRelationVO]] = None
