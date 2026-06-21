#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SettleDataDetail import SettleDataDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIssalarySettledataCreateModel(AlipayModel):
    data_date: Optional[str] = None
    settle_data: Optional[List[SettleDataDetail]] = None
