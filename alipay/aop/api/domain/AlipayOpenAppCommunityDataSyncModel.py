#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizData import BizData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppCommunityDataSyncModel(AlipayModel):
    action: Optional[str] = None
    batch_no: Optional[str] = None
    biz_type: Optional[str] = None
    data_list: Optional[List[BizData]] = None
    type: Optional[str] = None
