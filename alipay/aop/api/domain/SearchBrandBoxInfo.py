#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BoxExclusiveBase import BoxExclusiveBase
from alipay.aop.api.domain.BoxExclusiveKeyword import BoxExclusiveKeyword
from alipay.aop.api.domain.BoxExclusiveService import BoxExclusiveService
from alipay.aop.api.domain.BoxOrderStatusInfo import BoxOrderStatusInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBrandBoxInfo(AlipayModel):
    base_info: Optional[BoxExclusiveBase] = None
    box_status: Optional[str] = None
    box_type: Optional[str] = None
    brand_id: Optional[str] = None
    channel: Optional[str] = None
    ext_info: Optional[str] = None
    functions_order_info: Optional[BoxOrderStatusInfo] = None
    keywords: Optional[BoxExclusiveKeyword] = None
    operator_id: Optional[str] = None
    operator_type: Optional[str] = None
    related_accounts: Optional[List[BoxExclusiveService]] = None
    related_functions: Optional[List[BoxExclusiveService]] = None
