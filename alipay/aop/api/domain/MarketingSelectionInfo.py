#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MarketingItemSelection import MarketingItemSelection
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketingSelectionInfo(AlipayModel):
    selection_list: Optional[List[MarketingItemSelection]] = None
    use_mode: Optional[str] = None
