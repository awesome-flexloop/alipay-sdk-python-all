#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FinanceFileInfo import FinanceFileInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinancePurchaseInfo(AlipayModel):
    content: Optional[str] = None
    file_list: Optional[List[FinanceFileInfo]] = None
