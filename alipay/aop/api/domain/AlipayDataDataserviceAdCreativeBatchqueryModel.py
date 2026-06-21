#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdCreativeBatchqueryModel(AlipayModel):
    batch_tag: Optional[str] = None
    biz_token: Optional[str] = None
    current: Optional[str] = None
    group_outer_id: Optional[str] = None
    page_size: Optional[str] = None
    plan_outer_id: Optional[str] = None
    status: Optional[str] = None
