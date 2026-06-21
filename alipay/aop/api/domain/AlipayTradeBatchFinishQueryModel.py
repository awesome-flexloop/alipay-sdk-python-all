#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BatchFinishQueryInfo import BatchFinishQueryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeBatchFinishQueryModel(AlipayModel):
    query_info_list: Optional[List[BatchFinishQueryInfo]] = None
