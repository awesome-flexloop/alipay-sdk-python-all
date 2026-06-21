#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnvInfo import EnvInfo
from alipay.aop.api.domain.PaytoolRefundRequestDetail import PaytoolRefundRequestDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderRefundModel(AlipayModel):
    env_info: Optional[EnvInfo] = None
    order_no: Optional[str] = None
    refund_paytool_list: Optional[List[PaytoolRefundRequestDetail]] = None
    refund_reason: Optional[str] = None
    refund_request_no: Optional[str] = None
