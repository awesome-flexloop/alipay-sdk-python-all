#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FinSymbolDetail import FinSymbolDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinAdditionArgs(AlipayModel):
    end_date: Optional[str] = None
    selected_files: Optional[str] = None
    start_date: Optional[str] = None
    symbol_list: Optional[List[FinSymbolDetail]] = None
