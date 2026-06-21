#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationAnalysisCategoryRankAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    cate_id: Optional[str] = None
    cate_name: Optional[str] = None
    cate_traded_amt: Optional[OperationValueBaseDTO] = None
    cate_traded_refund_amt: Optional[OperationValueBaseDTO] = None
    cate_traded_sales_cnt: Optional[OperationValueLongDTO] = None
    cate_uv: Optional[OperationValueLongDTO] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
