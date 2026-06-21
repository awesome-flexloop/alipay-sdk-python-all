#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RetryDataItem import RetryDataItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DataSyncResponse(AlipayModel):
    batch_id: Optional[str] = None
    failed_num: Optional[str] = None
    retry_data_list: Optional[List[RetryDataItem]] = None
    success_num: Optional[str] = None
    total_num: Optional[str] = None
