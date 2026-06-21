#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BoxExclusiveBase import BoxExclusiveBase
from alipay.aop.api.domain.BoxExclusiveService import BoxExclusiveService
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyBoxExclusiveRequest(AlipayModel):
    base_info: Optional[BoxExclusiveBase] = None
    brand_id: Optional[str] = None
    default_keywords: Optional[str] = None
    item_id: Optional[str] = None
    keywords: Optional[str] = None
    operator_id: Optional[str] = None
    related_accounts: Optional[List[BoxExclusiveService]] = None
    related_functions: Optional[List[BoxExclusiveService]] = None
