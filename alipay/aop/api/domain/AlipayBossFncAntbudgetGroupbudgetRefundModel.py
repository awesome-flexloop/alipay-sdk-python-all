#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GbReleaseRequest import GbReleaseRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncAntbudgetGroupbudgetRefundModel(AlipayModel):
    batch_id: Optional[str] = None
    group_budget_release_request_list: Optional[List[GbReleaseRequest]] = None
    ns: Optional[str] = None
