#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationOverviewAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
    per_customer_price: Optional[OperationValueBaseDTO] = None
    per_unit_price: Optional[OperationValueBaseDTO] = None
    pid: Optional[str] = None
    pid_name: Optional[str] = None
    spu_expo_pv: Optional[OperationValueLongDTO] = None
    spu_month_repurchase_rate: Optional[OperationValueBaseDTO] = None
    spu_season_repurchase_rate: Optional[OperationValueBaseDTO] = None
    spu_uv: Optional[OperationValueLongDTO] = None
    spu_visit_add_user_cvr: Optional[OperationValueBaseDTO] = None
    spu_visit_cnt: Optional[OperationValueLongDTO] = None
    spu_visit_order_user_cvr: Optional[OperationValueBaseDTO] = None
    spu_visit_traded_user_cvr: Optional[OperationValueBaseDTO] = None
    tapp_add_order_cnt: Optional[OperationValueLongDTO] = None
    tapp_add_sku_cnt: Optional[OperationValueLongDTO] = None
    tapp_add_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_new_uv: Optional[OperationValueLongDTO] = None
    tapp_old_uv: Optional[OperationValueLongDTO] = None
    tapp_order_amt: Optional[OperationValueBaseDTO] = None
    tapp_order_cnt: Optional[OperationValueLongDTO] = None
    tapp_order_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_pv: Optional[OperationValueLongDTO] = None
    tapp_refund_amt: Optional[OperationValueBaseDTO] = None
    tapp_refund_cnt: Optional[OperationValueLongDTO] = None
    tapp_refund_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_traded_amt: Optional[OperationValueBaseDTO] = None
    tapp_traded_cnt: Optional[OperationValueLongDTO] = None
    tapp_traded_refund_user_cvr: Optional[OperationValueBaseDTO] = None
    tapp_traded_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_untraded_amt: Optional[OperationValueBaseDTO] = None
    tapp_untraded_cnt: Optional[OperationValueLongDTO] = None
    tapp_untraded_user_cnt: Optional[OperationValueLongDTO] = None
    tapp_uv: Optional[OperationValueLongDTO] = None
    tapp_visit_add_user_cvr: Optional[OperationValueBaseDTO] = None
    tapp_visit_order_user_cvr: Optional[OperationValueBaseDTO] = None
    tapp_visit_traded_user_cvr: Optional[OperationValueBaseDTO] = None
    tapp_visit_untraded_user_cvr: Optional[OperationValueBaseDTO] = None
    template: Optional[str] = None
