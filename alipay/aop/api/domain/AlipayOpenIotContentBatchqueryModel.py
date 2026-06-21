#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotContentBatchqueryModel(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    query_condition: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
