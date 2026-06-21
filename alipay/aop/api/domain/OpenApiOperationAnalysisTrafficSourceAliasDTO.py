#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationAnalysisTrafficSourceAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    first_source_type: Optional[str] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
    second_source_type: Optional[str] = None
    tapp_add_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_order_traded_user_cvr: Optional[OperationValueBaseDTO] = None
    tapp_order_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_traded_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_uv: Optional[OperationValueLongDTO] = None
    tapp_uv_rate: Optional[OperationValueBaseDTO] = None
    tapp_visit_order_user_cvr: Optional[OperationValueBaseDTO] = None
    tapp_visit_traded_user_cvr: Optional[OperationValueBaseDTO] = None
