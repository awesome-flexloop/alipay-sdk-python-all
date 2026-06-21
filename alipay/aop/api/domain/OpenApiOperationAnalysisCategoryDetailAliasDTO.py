#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationAnalysisCategoryDetailAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    cate_add_user_cnt: Optional[OperationValueLongDTO] = None
    cate_expo_pv: Optional[OperationValueLongDTO] = None
    cate_id: Optional[str] = None
    cate_month_repurchase_rate: Optional[OperationValueBaseDTO] = None
    cate_name: Optional[str] = None
    cate_order_traded_user_cvr: Optional[OperationValueBaseDTO] = None
    cate_order_user_cnt: Optional[OperationValueLongDTO] = None
    cate_pv_share_rate: Optional[OperationValueBaseDTO] = None
    cate_season_repurchase_rate: Optional[OperationValueBaseDTO] = None
    cate_traded_amt: Optional[OperationValueBaseDTO] = None
    cate_traded_sales_cnt: Optional[OperationValueLongDTO] = None
    cate_traded_share_rate: Optional[OperationValueBaseDTO] = None
    cate_traded_user_cnt: Optional[OperationValueLongDTO] = None
    cate_uv: Optional[OperationValueLongDTO] = None
    cate_visit_order_user_cvr: Optional[OperationValueBaseDTO] = None
    cate_visit_traded_user_cvr: Optional[OperationValueBaseDTO] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
