#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiRoyaltyDetailInfoPojo import OpenApiRoyaltyDetailInfoPojo
from alipay.aop.api.domain.SettleExtendParams import SettleExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeOrderSettleModel(AlipayModel):
    extend_params: Optional[SettleExtendParams] = None
    operator_id: Optional[str] = None
    out_request_no: Optional[str] = None
    royalty_mode: Optional[str] = None
    royalty_parameters: Optional[List[OpenApiRoyaltyDetailInfoPojo]] = None
    trade_no: Optional[str] = None
