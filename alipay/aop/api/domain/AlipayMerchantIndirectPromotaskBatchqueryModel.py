#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectPromotaskBatchqueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    group_mid: Optional[str] = None
    page_size: Optional[str] = None
