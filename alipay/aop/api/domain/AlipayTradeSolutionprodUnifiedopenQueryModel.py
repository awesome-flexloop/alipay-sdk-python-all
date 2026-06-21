#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeSolutionprodUnifiedopenQueryModel(AlipayModel):
    out_biz_no: Optional[str] = None
    uniopen_order_id: Optional[str] = None
