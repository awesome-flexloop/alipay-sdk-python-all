#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LinkFundResult import LinkFundResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkFundResponse(AlipayModel):
    fund_type: Optional[str] = None
    link_funds: Optional[List[LinkFundResult]] = None
