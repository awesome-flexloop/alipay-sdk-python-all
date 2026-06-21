#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceAntdaoMypointsPublishModel(AlipayModel):
    count: Optional[str] = None
    memo: Optional[str] = None
    method_name: Optional[str] = None
    sku_id: Optional[str] = None
