#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.QueryCriteria import QueryCriteria
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMessageDeliveryQueryModel(AlipayModel):
    query_criteria: Optional[QueryCriteria] = None
    record_id: Optional[str] = None
