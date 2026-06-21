#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LogisticInfo import LogisticInfo
from alipay.aop.api.domain.SpuInfo import SpuInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmSwOrderSyncModel(AlipayModel):
    amount: Optional[str] = None
    link_url: Optional[str] = None
    logistic_count: Optional[str] = None
    logistics: Optional[List[LogisticInfo]] = None
    order_create_time: Optional[str] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    spu_count: Optional[str] = None
    spus: Optional[List[SpuInfo]] = None
    status: Optional[str] = None
    sub_status: Optional[str] = None
    user_id: Optional[str] = None
