#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsHealthGiftBatchValidGiftResult(AlipayModel):
    biz_type: Optional[str] = None
    latest_policy_no: Optional[str] = None
    product_group_biz_type: Optional[str] = None
    sp_no: Optional[str] = None
