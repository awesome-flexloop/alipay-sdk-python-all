#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SettleConfirmExtendParams import SettleConfirmExtendParams
from alipay.aop.api.domain.SettleInfo import SettleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePeriodSettleConfirmModel(AlipayModel):
    extend_params: Optional[SettleConfirmExtendParams] = None
    out_request_no: Optional[str] = None
    settle_info: Optional[SettleInfo] = None
    trade_no: Optional[str] = None
