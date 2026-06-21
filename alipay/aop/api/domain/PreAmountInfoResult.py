#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PreAmountClauseResult import PreAmountClauseResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PreAmountInfoResult(AlipayModel):
    pre_amount_list: Optional[List[PreAmountClauseResult]] = None
    total_pre_mount: Optional[str] = None
