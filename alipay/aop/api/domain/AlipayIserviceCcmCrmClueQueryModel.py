#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayCondition import AlipayCondition
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmCrmClueQueryModel(AlipayModel):
    condition: Optional[List[AlipayCondition]] = None
    current_page: Optional[str] = None
    obj_code: Optional[str] = None
    page_size: Optional[str] = None
    tenant_id: Optional[str] = None
