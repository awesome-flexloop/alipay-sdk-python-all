#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BatchList import BatchList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftBatchInfo(AlipayModel):
    batch_list: Optional[List[BatchList]] = None
    batch_sub_title: Optional[str] = None
    gift_id: Optional[str] = None
