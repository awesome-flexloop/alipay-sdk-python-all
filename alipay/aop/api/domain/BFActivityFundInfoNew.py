#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BFActivityFundInfo import BFActivityFundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BFActivityFundInfoNew(AlipayModel):
    asset_type: Optional[str] = None
    fund_info_list: Optional[List[BFActivityFundInfo]] = None
    inst_id: Optional[str] = None
