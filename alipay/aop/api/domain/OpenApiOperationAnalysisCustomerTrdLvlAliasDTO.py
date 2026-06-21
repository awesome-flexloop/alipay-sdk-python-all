#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationAnalysisCustomerTrdLvlAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    level_all_uv: Optional[OperationValueLongDTO] = None
    level_uv: Optional[OperationValueLongDTO] = None
    level_uv_percent: Optional[OperationValueBaseDTO] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
    trade_level_granularity: Optional[OperationValueLongDTO] = None
    traded_level: Optional[str] = None
