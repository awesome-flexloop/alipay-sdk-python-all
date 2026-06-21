#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundInfo import RefundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeItemorderRefundModel(AlipayModel):
    order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    reason: Optional[str] = None
    refund_infos: Optional[List[RefundInfo]] = None
