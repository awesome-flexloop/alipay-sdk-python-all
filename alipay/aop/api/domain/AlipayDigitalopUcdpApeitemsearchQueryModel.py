#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApeSearchContext import ApeSearchContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApeitemsearchQueryModel(AlipayModel):
    context: Optional[ApeSearchContext] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    project_id: Optional[str] = None
    query: Optional[str] = None
    user_id: Optional[str] = None
