#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationAnalysisCustomerAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
    order_traded_user_cvr: Optional[OperationValueBaseDTO] = None
    tapp_order_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_traded_user_cnt: Optional[OperationValueLongDTO] = None
    traded_user_cvr: Optional[OperationValueBaseDTO] = None
    user_type: Optional[str] = None
    uv: Optional[OperationValueLongDTO] = None
    visit_order_user_cvr: Optional[OperationValueBaseDTO] = None
