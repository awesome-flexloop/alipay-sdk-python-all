#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessRelationChangeshopBatchqueryModel(AlipayModel):
    group_id: Optional[str] = None
    group_sub_type: Optional[str] = None
    group_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    process_status: Optional[str] = None
