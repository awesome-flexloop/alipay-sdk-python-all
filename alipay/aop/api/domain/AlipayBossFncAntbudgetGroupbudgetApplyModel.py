#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GbApplyRequest import GbApplyRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncAntbudgetGroupbudgetApplyModel(AlipayModel):
    batch_id: Optional[str] = None
    group_budget_apply_request_list: Optional[List[GbApplyRequest]] = None
    ns: Optional[str] = None
