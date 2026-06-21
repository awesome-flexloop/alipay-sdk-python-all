#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationAnalysisGoodsDetailAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    cate_id: Optional[str] = None
    cate_name: Optional[str] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
    spu_add_user_cnt: Optional[OperationValueLongDTO] = None
    spu_cate_pv_share_rate: Optional[OperationValueBaseDTO] = None
    spu_cate_traded_share_rate: Optional[OperationValueBaseDTO] = None
    spu_expo_pv: Optional[OperationValueLongDTO] = None
    spu_id: Optional[str] = None
    spu_month_repurchase_rate: Optional[OperationValueBaseDTO] = None
    spu_name: Optional[str] = None
    spu_order_traded_user_cvr: Optional[OperationValueBaseDTO] = None
    spu_order_user_cnt: Optional[OperationValueLongDTO] = None
    spu_season_repurchase_rate: Optional[OperationValueBaseDTO] = None
    spu_traded_amt: Optional[OperationValueBaseDTO] = None
    spu_traded_sales_cnt: Optional[OperationValueLongDTO] = None
    spu_traded_user_cnt: Optional[OperationValueLongDTO] = None
    spu_uv: Optional[OperationValueLongDTO] = None
    spu_visit_order_user_cvr: Optional[OperationValueBaseDTO] = None
    spu_visit_traded_user_cvr: Optional[OperationValueBaseDTO] = None
