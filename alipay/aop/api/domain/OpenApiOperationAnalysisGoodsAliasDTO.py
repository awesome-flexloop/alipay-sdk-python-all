#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationAnalysisGoodsAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
    per_customer_price: Optional[OperationValueBaseDTO] = None
    per_unit_price: Optional[OperationValueBaseDTO] = None
    spu_add_order_cnt: Optional[OperationValueLongDTO] = None
    spu_add_sku_cnt: Optional[OperationValueLongDTO] = None
    spu_add_user_cnt: Optional[OperationValueLongDTO] = None
    spu_expo_pv: Optional[OperationValueLongDTO] = None
    spu_month_repurchase_rate: Optional[OperationValueBaseDTO] = None
    spu_order_amt: Optional[OperationValueBaseDTO] = None
    spu_order_cnt: Optional[OperationValueLongDTO] = None
    spu_order_user_cnt: Optional[OperationValueLongDTO] = None
    spu_refund_amt: Optional[OperationValueBaseDTO] = None
    spu_refund_cnt: Optional[OperationValueLongDTO] = None
    spu_refund_user_cnt: Optional[OperationValueLongDTO] = None
    spu_season_repurchase_rate: Optional[OperationValueBaseDTO] = None
    spu_traded_amt: Optional[OperationValueBaseDTO] = None
    spu_traded_cnt: Optional[OperationValueLongDTO] = None
    spu_traded_refund_user_cvr: Optional[OperationValueBaseDTO] = None
    spu_traded_user_cnt: Optional[OperationValueLongDTO] = None
    spu_untraded_amt: Optional[OperationValueBaseDTO] = None
    spu_untraded_cnt: Optional[OperationValueLongDTO] = None
    spu_untraded_user_cnt: Optional[OperationValueLongDTO] = None
    spu_uv: Optional[OperationValueLongDTO] = None
    spu_visit_add_user_cvr: Optional[OperationValueBaseDTO] = None
    spu_visit_cnt: Optional[OperationValueLongDTO] = None
    spu_visit_order_user_cvr: Optional[OperationValueBaseDTO] = None
    spu_visit_traded_user_cvr: Optional[OperationValueBaseDTO] = None
    spu_visit_untrade_user_cvr: Optional[OperationValueBaseDTO] = None
